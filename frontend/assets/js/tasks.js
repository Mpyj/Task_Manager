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
        renderTasks(tasks);
    } catch (error) {
        console.error('Error loading tasks:', error);
        showError('Failed to load tasks');
    }
}

function renderTasks(tasks) {
    const container = document.getElementById('taskList');
    if (!container) return;
    
    if (tasks.length === 0) {
        container.innerHTML = '<p class="text-center text-muted" style="padding:40px;">No tasks found. Add one!</p>';
        return;
    }
    
    container.innerHTML = tasks.map(task => `
        <div class="task-card ${task.status === 'done' ? 'done' : ''} ${task.priority}">
            <button class="task-done-btn ${task.status === 'done' ? 'checked' : ''}" 
                    onclick="completeTask(${task.id})" 
                    ${task.status === 'done' ? 'disabled' : ''}>
                ✓
            </button>
            <div class="task-content">
                <div class="task-title">${task.title}</div>
                <div class="task-meta">
                    <span class="priority-badge priority-${task.priority}">${task.priority}</span>
                    ${task.due_date ? `<span>📅 ${task.due_date}</span>` : ''}
                    <span>⚡ +${task.xp_reward} XP</span>
                    ${task.status === 'done' ? '<span class="text-success">✅ Done</span>' : ''}
                </div>
            </div>
            <div class="task-actions">
                <button class="icon-btn" onclick="editTaskForm(${task.id})" title="Edit">✏️</button>
                <button class="icon-btn danger" onclick="deleteTaskConfirm(${task.id})" title="Delete">🗑️</button>
            </div>
        </div>
    `).join('');
}

function setupEventListeners() {
    // Add task button
    document.getElementById('addTaskBtn')?.addEventListener('click', () => {
        document.getElementById('addTaskModal').style.display = 'flex';
        document.getElementById('modalTitle').textContent = 'Add New Task';
        document.getElementById('taskId').value = '';
        document.getElementById('taskTitle').value = '';
        document.getElementById('taskPriority').value = 'medium';
        document.getElementById('taskDueDate').value = '';
        document.getElementById('taskXp').value = '10';
    });
    
    // Close modal
    document.getElementById('closeModal')?.addEventListener('click', () => {
        document.getElementById('addTaskModal').style.display = 'none';
    });
    
    // Save task
    document.getElementById('saveTaskBtn')?.addEventListener('click', saveTask);
    
    // Filter buttons
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentFilter = this.dataset.filter;
            loadTasks();
        });
    });
    
    // Priority filter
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
    const id = document.getElementById('taskId').value;
    const title = document.getElementById('taskTitle').value;
    const priority = document.getElementById('taskPriority').value;
    const dueDate = document.getElementById('taskDueDate').value;
    const xpReward = document.getElementById('taskXp').value;
    
    if (!title) {
        showError('Please enter a task title');
        return;
    }
    
    try {
        if (id) {
            await updateTask(id, { title, priority, due_date: dueDate || null });
        } else {
            await createTask({ title, priority, due_date: dueDate || null, xp_reward: xpReward });
        }
        
        document.getElementById('addTaskModal').style.display = 'none';
        loadTasks();
    } catch (error) {
        showError(error.message);
    }
}

async function completeTask(taskId) {
    try {
        const result = await completeTask(taskId);
        alert(`✅ Task completed! +${result.xp_gained} XP`);
        if (result.leveled_up) {
            alert(`🎉 Level Up! You are now Level ${result.level}!`);
        }
        loadTasks();
    } catch (error) {
        alert(error.message);
    }
}

function editTaskForm(taskId) {
    const task = document.querySelector(`[data-id="${taskId}"]`);
    // Simple approach: fetch and edit
    document.getElementById('addTaskModal').style.display = 'flex';
    document.getElementById('modalTitle').textContent = 'Edit Task';
    document.getElementById('taskId').value = taskId;
    // You'd normally fetch task details here
}

async function deleteTaskConfirm(taskId) {
    if (confirm('Are you sure you want to delete this task?')) {
        try {
            await deleteTask(taskId);
            loadTasks();
        } catch (error) {
            showError(error.message);
        }
    }
}

function showError(message) {
    alert(message);
}