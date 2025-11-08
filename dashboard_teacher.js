// Logout button
document.getElementById("logoutBtn")?.addEventListener("click", function(){
  if(confirm("Do you want to logout?")){
    window.location.href="index.html";
  }
});

// ===== Teacher Dashboard Data =====

// Timetable (faculty teaching schedule)
const timetableData = [
  "Monday: Data Structures - 10:00AM, Digital Electronics - 2:00PM",
  "Tuesday: Operating Systems - 9:00AM, Software Engineering - 1:00PM",
  "Wednesday: Computer Networks - 11:00AM, AI Lab - 3:00PM",
  "Thursday: Database Management Systems - 10:00AM, Compiler Design - 12:00PM",
  "Friday: Machine Learning - 9:00AM, Project Guidance - 2:00PM",
  "Saturday: Research Seminar - 10:00AM, Faculty Mentoring Session - 1:00PM"
];


// Upcoming Events (for faculty)
const eventsData = [
  "Faculty Development Program on AI - 28 Sep 2025",
  "Research Paper Submission Deadline - 5 Oct 2025",
  "National Conference on Data Science - 12 Oct 2025",
  "Departmental Research Review - 20 Oct 2025",
   "Workshop on Advanced Teaching Methods - 25 Oct 2025",
  "Faculty Orientation for New Academic Session - 2 Nov 2025",
  "International Symposium on Emerging Technologies - 10 Nov 2025"
];


// Notifications (faculty specific)
const notificationsData = [
  "Faculty meeting on 29 Sep 2025 at 3:00PM",
  "Submit grades for Assignment 2 by 30 Sep 2025",
  "Prepare invigilation duty schedule for mid-terms",
  "Upload lecture notes for Operating Systems by 1 Oct 2025",
  "Submit research progress report by 5 Oct 2025",
  "Attend departmental review meeting on 7 Oct 2025 at 11:00AM",
  "Update course materials for next semester by 15 Oct 2025"
];


// Daily/Weekly Schedule (faculty duties)
const scheduleData = [
  "Today: AI Lab - 3:00PM, Project Guidance - 5:00PM",
  "Tomorrow: Research Seminar - 11:00AM, DBMS Lecture - 2:00PM",
  "This Week: Mid-term exam invigilation duty - Friday 9:00AM",
  "Monday: Department meeting - 10:00AM, Lab Maintenance Check - 4:00PM",
  "Wednesday: Guest Lecture on Data Analytics - 12:00PM",
  "Next Week: Faculty Training on LMS Tools - Tuesday 11:00AM"
];


// Academic Calendar (faculty perspective)
const calendarData = [
  "Mid-Term Exams: 10-15 Oct 2025 (Invigilation Duty Assigned)",
  "Final Exams: 10-20 Dec 2025 (Evaluation Period: 21-30 Dec 2025)",
  "Winter Break: 21 Dec 2025 - 5 Jan 2026",
  "Research Proposal Submission: 25 Jan 2026",
  "Internal Project Reviews: 10 Feb 2026",
  "Cultural & Technical Fest Coordination: 10-12 Mar 2026",
  "End Semester Paper Evaluation: 21-30 May 2026"
];


// Populate cards
function populateCard(id, data){
  const card = document.getElementById(id);
  card.innerHTML += data.map(item => `<p>• ${item}</p>`).join('');
}

populateCard("timetableCard", timetableData);
populateCard("eventsCard", eventsData);
populateCard("notificationsCard", notificationsData);
populateCard("scheduleCard", scheduleData);
populateCard("calendarCard", calendarData);

// ===== Helper functions =====
function renderAssignments() {
  const assignmentList = document.getElementById("assignmentList");
  let assignments = JSON.parse(localStorage.getItem("assignments")) || [];
  assignmentList.innerHTML = "";
  assignments.forEach(a => {
    const li = document.createElement("li");
    li.textContent = `${a.title} - Due: ${a.due}`;
    assignmentList.appendChild(li);
  });
}

function renderNotices() {
  const noticeList = document.getElementById("noticeList");
  let notices = JSON.parse(localStorage.getItem("notices")) || [];
  noticeList.innerHTML = "";
  notices.forEach(n => {
    const li = document.createElement("li");
    li.textContent = n;
    noticeList.appendChild(li);
  });
}

// Initial render
renderAssignments();
renderNotices();

// ===== POST ASSIGNMENTS =====
document.getElementById("postAssignmentBtn").addEventListener("click", function(){
  const title = document.getElementById("assignmentTitle").value.trim();
  const due = document.getElementById("assignmentDue").value.trim();
  if(title && due){
    let assignments = JSON.parse(localStorage.getItem("assignments")) || [];
    assignments.push({title, due});
    localStorage.setItem("assignments", JSON.stringify(assignments));
    renderAssignments();
    document.getElementById("assignmentTitle").value = "";
    document.getElementById("assignmentDue").value = "";
  } else {
    alert("Please enter both title and due date.");
  }
});

// ===== POST NOTICES =====
document.getElementById("postNoticeBtn").addEventListener("click", function(){
  const notice = document.getElementById("noticeTitle").value.trim();
  if(notice){
    let notices = JSON.parse(localStorage.getItem("notices")) || [];
    notices.push(notice);
    localStorage.setItem("notices", JSON.stringify(notices));
    renderNotices();
    document.getElementById("noticeTitle").value = "";
  } else {
    alert("Please enter notice text.");
  }
});

// ===== RESET BUTTONS =====
// Reset Assignments
document.getElementById("resetAssignmentsBtn").addEventListener("click", function(){
  if(confirm("Are you sure you want to reset all assignments?")){
    localStorage.removeItem("assignments"); // remove from storage
    renderAssignments(); // clear teacher dashboard
    alert("All assignments have been reset!");
  }
});

// Reset Notices
document.getElementById("resetNoticesBtn").addEventListener("click", function(){
  if(confirm("Are you sure you want to reset all notices?")){
    localStorage.removeItem("notices"); // remove from storage
    renderNotices(); // clear teacher dashboard
    alert("All notices have been reset!");
  }
});



// To-do list

// To-Do List Functionality
document.addEventListener('DOMContentLoaded', function() {
    const todoInput = document.getElementById('todoInput');
    const addTodoBtn = document.getElementById('addTodoBtn');
    const todoItems = document.getElementById('todoItems');

    // Add new todo item
    function addTodoItem(taskText) {
        if (taskText.trim() === '') return;

        const listItem = document.createElement('li');
        listItem.className = 'todo-item';
        
        listItem.innerHTML = `
            <label>
                <input type="checkbox">
                <span class="task-label">${taskText}</span>
            </label>
            <button class="todo-delete">🗑️</button>
        `;

        // Add event listener for checkbox
        const checkbox = listItem.querySelector('input[type="checkbox"]');
        checkbox.addEventListener('change', function() {
            const taskLabel = listItem.querySelector('.task-label');
            if (this.checked) {
                taskLabel.style.textDecoration = 'line-through';
                taskLabel.style.color = '#a1ffa1';
            } else {
                taskLabel.style.textDecoration = 'none';
                taskLabel.style.color = '#eaeaea';
            }
        });

        // Add event listener for delete button
        const deleteBtn = listItem.querySelector('.todo-delete');
        deleteBtn.addEventListener('click', function() {
            listItem.remove();
            saveTodos(); // Save to localStorage after deletion
        });

        todoItems.appendChild(listItem);
        saveTodos(); // Save to localStorage after adding
    }

    // Event listener for Add button
    addTodoBtn.addEventListener('click', function() {
        const taskText = todoInput.value;
        addTodoItem(taskText);
        todoInput.value = ''; // Clear input field
    });

    // Event listener for Enter key in input field
    todoInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const taskText = todoInput.value;
            addTodoItem(taskText);
            todoInput.value = ''; // Clear input field
        }
    });

    // Save todos to localStorage
    function saveTodos() {
        const todos = [];
        const todoElements = document.querySelectorAll('.todo-item');
        
        todoElements.forEach(item => {
            const taskText = item.querySelector('.task-label').textContent;
            const isCompleted = item.querySelector('input[type="checkbox"]').checked;
            todos.push({ text: taskText, completed: isCompleted });
        });
        
        localStorage.setItem('teacherTodos', JSON.stringify(todos));
    }

    // Load todos from localStorage
    function loadTodos() {
        const savedTodos = localStorage.getItem('teacherTodos');
        if (savedTodos) {
            const todos = JSON.parse(savedTodos);
            
            // Clear existing todos first
            todoItems.innerHTML = '';
            
            todos.forEach(todo => {
                const listItem = document.createElement('li');
                listItem.className = 'todo-item';
                
                listItem.innerHTML = `
                    <label>
                        <input type="checkbox" ${todo.completed ? 'checked' : ''}>
                        <span class="task-label" style="${todo.completed ? 'text-decoration: line-through; color: #a1ffa1;' : 'text-decoration: none; color: #eaeaea;'}">${todo.text}</span>
                    </label>
                    <button class="todo-delete">🗑️</button>
                `;

                // Add event listeners
                const checkbox = listItem.querySelector('input[type="checkbox"]');
                checkbox.addEventListener('change', function() {
                    const taskLabel = listItem.querySelector('.task-label');
                    if (this.checked) {
                        taskLabel.style.textDecoration = 'line-through';
                        taskLabel.style.color = '#a1ffa1';
                    } else {
                        taskLabel.style.textDecoration = 'none';
                        taskLabel.style.color = '#eaeaea';
                    }
                    saveTodos(); // Save when checkbox state changes
                });

                const deleteBtn = listItem.querySelector('.todo-delete');
                deleteBtn.addEventListener('click', function() {
                    listItem.remove();
                    saveTodos();
                });

                todoItems.appendChild(listItem);
            });
        }
    }

    // Load existing todos when page loads
    loadTodos();

    // Add event listeners to existing todo items (if any)
    document.querySelectorAll('.todo-item').forEach(item => {
        const checkbox = item.querySelector('input[type="checkbox"]');
        const deleteBtn = item.querySelector('.todo-delete');

        checkbox.addEventListener('change', function() {
            const taskLabel = item.querySelector('.task-label');
            if (this.checked) {
                taskLabel.style.textDecoration = 'line-through';
                taskLabel.style.color = '#7dc17dff';
            } else {
                taskLabel.style.textDecoration = 'none';
                taskLabel.style.color = '#0d0c0cff';
            }
            saveTodos();
        });

        deleteBtn.addEventListener('click', function() {
            item.remove();
            saveTodos();
        });
    });
});









// AI Recommendations Section
function showAiRecoToast(message) {
  const toast = document.getElementById('ai-reco-toast');
  toast.textContent = message;
  toast.style.display = 'block';
  toast.style.opacity = '1';
  setTimeout(() => {
    toast.style.opacity = '0';
  }, 1500);
  setTimeout(() => {
    toast.style.display = 'none';
  }, 1800);
}

document.querySelectorAll('#ai-recommendations .reco-action').forEach(button => {
  button.addEventListener('click', function () {
    const recoText = this.closest('.ai-reco-item').querySelector('.reco-title').textContent;
    let actionMessage = '';
    if (this.classList.contains('auto-assign')) {
      actionMessage = `Auto-assigned: "${recoText}" to selected students!`;
    } else if (this.classList.contains('generate-quiz')) {
      actionMessage = `Quiz generated for: "${recoText}"`;
    } else if (this.classList.contains('set-reminder')) {
      actionMessage = `Reminder set for: "${recoText}"`;
    } else {
      actionMessage = `"${recoText}" action completed.`;
    }
    showAiRecoToast(actionMessage);
  });
});
