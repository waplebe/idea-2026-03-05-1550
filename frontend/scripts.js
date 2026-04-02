document.addEventListener('DOMContentLoaded', function() {
    const addTaskBtn = document.getElementById('addTaskBtn');
    const taskList = document.getElementById('taskList');

    addTaskBtn.addEventListener('click', function() {
        // Implement adding task functionality here (e.g., using fetch API)
        const newTask = {
            title: "New Task",
            description: "New Task Description"
        };
        fetch('/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(newTask)
        })
        .then(response => response.json())
        .then(data => {
            taskList.innerHTML = ''; // Clear existing tasks
            const taskItem = document.createElement('div');
            taskItem.textContent = `${data.title} - ${data.description}`;
            taskList.appendChild(taskItem);
        })
        .catch(error => {
            console.error('Error fetching tasks:', error);
            taskList.innerHTML = 'Error fetching tasks.';
        });
    });

    // Fetch tasks from the backend
    fetch('/tasks')
        .then(response => response.json())
        .then(tasks => {
            taskList.innerHTML = ''; // Clear existing tasks
            tasks.forEach(task => {
                const taskItem = document.createElement('div');
                taskItem.textContent = `${task.title} - ${task.description}`;
                taskList.appendChild(taskItem);
            });
        })
        .catch(error => {
            console.error('Error fetching tasks:', error);
            taskList.innerHTML = 'Error fetching tasks.';
        });
});