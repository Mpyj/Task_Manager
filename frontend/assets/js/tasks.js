// frontend/assets/js/tasks.js

document.addEventListener('DOMContentLoaded', function() {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }
    
    loadTasks();
    setupEventListeners();
});

let currentFilter = 'all';
let currentPriority = 'all';

async function loadTasks() {
    try {
        const filters = {};
        if (currentFilter !== 'all') filters.date = currentFilter;
        if (currentPriority !== 'all') filters.priority = currentPriority;
        
        const tasks = await getTasks(filters);
        renderTasks(tasks || []);
    } catch (error) {
        console.error('Error loading tasks:', error);
    }
}

function renderTasks(tasks) {
    const container = document.getElementById('taskList');
    if (!container) return;
    
    if (!tasks || tasks.length === 0) {
        container.innerHTML = '<p class="text-center text-muted" style="padding:40px;">No tasks found. Add one! ✨</p>';
        return;
    }
    
    container.innerHTML = tasks.map(task => {
        const totalSubs = task.subtasks ? task.subtasks.length : 0;
        const doneSubs = task.subtasks ? task.subtasks.filter(s => s.is_done).length : 0;
        const progress = totalSubs > 0 ? Math.round((doneSubs / totalSubs) * 100) : 0;
        
        return `
            <div class="task-card ${task.status === 'done' ? 'done' : ''}" data-id="${task.id}">
                <button class="task-done-btn ${task.status === 'done' ? 'checked' : ''}" 
                        onclick="completeTaskHandler(${task.id})" 
                        ${task.status === 'done' ? 'disabled' : ''}>
                    ✓
                </button>
                <div class="task-content">
                    <div class="task-title">${task.title}</div>
                    <div class="task-meta">
                        <span class="priority-badge priority-${task.priority}">${task.priority}</span>
                        ${task.due_date ? `<span>📅 ${task.due_date}</span>` : ''}
                        <span>⚡ +${task.xp_reward || 10} XP</span>
                        ${totalSubs > 0 ? `<span>📊 ${progress}%</span>` : ''}
                        ${task.status === 'done' ? '<span class="text-success">✅ Done</span>' : ''}
                    </div>
                    
                    ${totalSubs > 0 ? `
                        <div class="progress-bar-mini">
                            <div class="progress-fill-mini" style="width:${progress}%;"></div>
                        </div>
                    ` : ''}
                    
                    <div class="subtask-list">
                        ${(task.subtasks || []).map(sub => `
                            <div class="subtask-item ${sub.is_done ? 'done' : ''}">
                                <button class="subtask-check ${sub.is_done ? 'checked' : ''}" 
                                        onclick="toggleSubtask(${sub.id}, ${task.id})">
                                    ${sub.is_done ? '✓' : ''}
                                </button>
                                <span>${sub.title}</span>
                                <button class="subtask-delete" onclick="deleteSubtask(${sub.id}, ${task.id})" title="Delete step">🗑️</button>
                            </div>
                        `).join('')}
                    </div>
                    
                    ${task.status !== 'done' ? `
                        <button class="add-subtask-btn" onclick="addSubtaskPrompt(${task.id})">+ Add step</button>
                    ` : ''}
                </div>
                <div class="task-actions">
                    <button class="icon-btn" onclick="editTaskForm(${task.id})" title="Edit">✏️</button>
                    <button class="icon-btn danger" onclick="deleteTaskConfirm(${task.id})" title="Delete">🗑️</button>
                </div>
            </div>
        `;
    }).join('');
}

function setupEventListeners() {
    document.getElementById('addTaskBtn')?.addEventListener('click', () => {
        document.getElementById('addTaskModal').style.display = 'flex';
        document.getElementById('modalTitle').textContent = 'Add New Task';
        document.getElementById('taskId').value = '';
        document.getElementById('taskTitle').value = '';
        document.getElementById('taskPriority').value = 'medium';
        document.getElementById('taskDueDate').value = '';
        document.getElementById('taskXp').value = '10';
    });
    
    document.getElementById('closeModal')?.addEventListener('click', () => {
        document.getElementById('addTaskModal').style.display = 'none';
    });
    
    document.getElementById('saveTaskBtn')?.addEventListener('click', saveTask);
    
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentFilter = this.dataset.filter;
            loadTasks();
        });
    });
    
    document.querySelectorAll('.priority-filter-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.priority-filter-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentPriority = this.dataset.priority;
            loadTasks();
        });
    });
}

async function saveTask() {
    const id = document.getElementById('taskId')?.value;
    const title = document.getElementById('taskTitle')?.value;
    const priority = document.getElementById('taskPriority')?.value;
    const dueDate = document.getElementById('taskDueDate')?.value;
    const xpReward = document.getElementById('taskXp')?.value;
    
    if (!title) {
        alert('Please enter a task title');
        return;
    }
    
    const params = new URLSearchParams();
    params.append('title', title);
    if (priority) params.append('priority', priority);
    if (dueDate) params.append('due_date', dueDate);
    if (xpReward) params.append('xp_reward', xpReward);
    
    try {
        if (id) {
            await fetch(`https://task-manager-0maw.onrender.com/tasks/${id}?${params.toString()}`, {
                method: 'PUT',
                headers: { 'Authorization': 'Bearer ' + getToken() }
            });
        } else {
            await fetch(`https://task-manager-0maw.onrender.com/tasks/?${params.toString()}`, {
                method: 'POST',
                headers: { 'Authorization': 'Bearer ' + getToken() }
            });
        }
        
        document.getElementById('addTaskModal').style.display = 'none';
        loadTasks();
    } catch (error) {
        alert('Error saving task');
    }
}

async function completeTaskHandler(taskId) {
    try {
        const result = await completeTask(taskId);
        const xpGained = result?.xp_gained || 0;
        const leveledUp = result?.leveled_up || false;
        const level = result?.level || 1;
        
        alert('✅ Task completed! +' + xpGained + ' XP');
        
        if (leveledUp) {
            alert('🎉 Level Up! You are now Level ' + level + '!');
        }
        
        loadTasks();
    } catch (error) {
        alert(error.message || 'Error completing task');
    }
}

async function deleteTaskConfirm(taskId) {
    if (confirm('Are you sure you want to delete this task?')) {
        try {
            await deleteTask(taskId);
            loadTasks();
        } catch (error) {
            alert('Error deleting task');
        }
    }
}

function editTaskForm(taskId) {
    document.getElementById('addTaskModal').style.display = 'flex';
    document.getElementById('modalTitle').textContent = 'Edit Task';
    document.getElementById('taskId').value = taskId;
}

// ═══════════════════════════════════════
// ══════ SubTask Functions ════════════
// ═══════════════════════════════════════

async function toggleSubtask(subtaskId, taskId) {
    try {
        await fetch(`https://task-manager-0maw.onrender.com/tasks/subtasks/${subtaskId}/toggle`, {
            method: 'PUT',
            headers: { 'Authorization': 'Bearer ' + getToken() }
        });
        loadTasks();
    } catch(e) {
        console.error('Error toggling subtask:', e);
    }
}

async function deleteSubtask(subtaskId, taskId) {
    if (!confirm('Delete this step?')) return;
    
    try {
        await fetch(`https://task-manager-0maw.onrender.com/tasks/subtasks/${subtaskId}`, {
            method: 'DELETE',
            headers: { 'Authorization': 'Bearer ' + getToken() }
        });
        loadTasks();
    } catch(e) {
        console.error('Error deleting subtask:', e);
    }
}

async function addSubtaskPrompt(taskId) {
    const title = prompt('📝 Enter step title:');
    if (!title || !title.trim()) return;
    
    try {
        await fetch(`https://task-manager-0maw.onrender.com/${taskId}/subtasks?title=${encodeURIComponent(title.trim())}`, {
            method: 'POST',
            headers: { 'Authorization': 'Bearer ' + getToken() }
        });
        loadTasks();
    } catch(e) {
        alert('Error adding step');
    }
}