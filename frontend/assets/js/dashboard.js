// frontend/assets/js/dashboard.js

document.addEventListener('DOMContentLoaded', async function() {
    console.log('✅ Dashboard DOM loaded');
    
    // چک کردن لاگین بودن
    if (!isLoggedIn()) {
        console.log('🔴 Not logged in, redirecting to login...');
        window.location.href = 'login.html';
        return;
    }

    console.log('🟢 User is logged in, loading dashboard...');
    await loadDashboard();
});

async function loadDashboard() {
    try {
        console.log('📊 Loading user data...');
        const user = await getCurrentUser();
        console.log('👤 User:', user);
        updateUserInfo(user);

        console.log('📈 Loading stats...');
        const stats = await getUserStats();
        console.log('📊 Stats:', stats);
        updateStats(stats);

        console.log('📅 Loading today tasks...');
        const tasks = await getTasks({ date: 'today' });
        console.log('📋 Tasks:', tasks);
        updateTaskList(tasks);

        console.log('🏆 Loading achievements...');
        const achievements = await getAchievements();
        console.log('🏅 Achievements:', achievements);
        updateAchievements(achievements);

    } catch (error) {
        console.error('❌ Error loading dashboard:', error);
        
        // اگه ارور 401 بود (توکن منقضی)، برو به لاگین
        if (error.message && error.message.includes('401')) {
            console.log('🔴 Token expired, redirecting to login...');
            localStorage.removeItem('token');
            window.location.href = 'login.html';
        }
    }
}

function updateUserInfo(user) {
    if (!user) return;
    
    const nameEl = document.getElementById('userName');
    if (nameEl) nameEl.textContent = user.full_name || user.username || 'User';

    const levelEl = document.getElementById('userLevel');
    if (levelEl) levelEl.textContent = 'Level ' + (user.level || 1);

    const xpEl = document.getElementById('userXp');
    if (xpEl) xpEl.textContent = (user.xp || 0) + ' XP';

    const avatarEl = document.getElementById('userAvatar');
    if (avatarEl) {
        // اگه عکس داره، عکس رو نشون بده
        if (user.avatar_url) {
            avatarEl.innerHTML = `<img src="https://task-manager-0maw.onrender.com${user.avatar_url}" style="width:100%; height:100%; object-fit:cover; border-radius:50%;">`;
        } else {
            // اگه عکس نداره، حرف اول اسم رو نشون بده
            const name = user.full_name || user.username || 'U';
            avatarEl.textContent = name.charAt(0).toUpperCase();
        }
    }
}

function updateStats(stats) {
    if (!stats) return;
    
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
        container.innerHTML = '<p style="text-align:center; color:var(--ink-muted); padding:20px;">No tasks for today 🎉</p>';
        return;
    }

    container.innerHTML = tasks.map(task => {
        const isDone = task.status === 'done';
        return `
            <div class="task-item ${isDone ? 'done' : ''}">
                <button class="task-check ${isDone ? 'checked' : ''}" 
                        onclick="toggleTask(${task.id})"
                        ${isDone ? 'disabled' : ''}>
                    ${isDone ? '✓' : ''}
                </button>
                <div class="task-info">
                    <div class="task-name">${task.title}</div>
                    <div class="task-meta">${task.priority} • +${task.xp_reward || 10} XP</div>
                </div>
            </div>
        `;
    }).join('');
}

function updateAchievements(achievements) {
    const container = document.getElementById('latestAchievement');
    if (!container) return;

    if (!achievements || achievements.length === 0) {
        container.innerHTML = '<p style="text-align:center; color:var(--ink-muted); padding:20px;">No achievements yet. Keep going! 🚀</p>';
        return;
    }

    const unlocked = achievements.filter(a => a.unlocked);
    
    if (unlocked.length === 0) {
        container.innerHTML = '<p style="text-align:center; color:var(--ink-muted); padding:20px;">No achievements unlocked yet. Complete tasks to earn them! 🏆</p>';
        return;
    }

    // آخرین دستاورد باز شده
    const latest = unlocked[unlocked.length - 1];
    
    container.innerHTML = `
        <div class="achievement-badge">
            <span>🏆</span>
            <div>
                <strong>${latest.name}</strong>
                <p style="color:var(--ink-muted); font-size:12px; margin-top:4px;">${latest.description}</p>
                <p style="color:var(--accent); font-size:11px; margin-top:4px;">+${latest.xp_reward} XP</p>
            </div>
        </div>
    `;
}

// تابع گلوبال برای دکمه‌های تسک
async function toggleTask(taskId) {
    try {
        console.log('🔄 Completing task:', taskId);
        const result = await completeTask(taskId);
        
        const xpGained = result?.xp_gained || 0;
        const leveledUp = result?.leveled_up || false;
        const level = result?.level || 1;
        
        alert('✅ Task completed! +' + xpGained + ' XP');
        
        if (leveledUp) {
            alert('🎉 Level Up! You are now Level ' + level + '!');
        }
        
        // رفرش داشبورد
        await loadDashboard();
        
    } catch (error) {
        console.error('❌ Error completing task:', error);
        alert(error.message || 'Error completing task');
    }
}