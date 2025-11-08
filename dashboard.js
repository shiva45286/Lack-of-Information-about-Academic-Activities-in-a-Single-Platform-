// ===== Sidebar Active Highlight =====

// Highlight sidebar active link on click
document.querySelectorAll('.sidebar-link').forEach(link => {
  link.addEventListener('click', function() {
    document.querySelectorAll('.sidebar-link').forEach(btn => btn.classList.remove('active'));
    this.classList.add('active');
  });
});

// Highlight correct link on page load (based on URL hash)
window.addEventListener('DOMContentLoaded', () => {
  const hash = window.location.hash;
  if (hash) {
    const activeLink = document.querySelector('.sidebar-link[href="' + hash + '"]');
    if (activeLink) {
      document.querySelectorAll('.sidebar-link').forEach(btn => btn.classList.remove('active'));
      activeLink.classList.add('active');
    }
  }
});

// ===== Logout Button =====
document.getElementById("logoutBtn")?.addEventListener("click", function(){
  if(confirm("Do you want to logout?")){
    window.location.href="index.html";
  }
});

// ===== Sample Static Data (Engineering Subjects) =====
const timetableData = [
  "Monday: Data Structures - 10:00AM, Computer Networks - 12:00PM, Digital Electronics - 3:00PM",
  "Tuesday: Database Management Systems - 9:00AM, Operating Systems - 11:00AM, AI Fundamentals - 2:00PM",
  "Wednesday: Software Engineering - 10:00AM, Microprocessors - 12:00PM, Machine Learning - 4:00PM",
  "Thursday: Cloud Computing - 9:30AM, Compiler Design - 11:30AM, Web Development - 2:30PM",
  "Friday: Theory of Computation - 10:00AM, Cyber Security - 1:00PM, IoT & Embedded Systems - 3:00PM",
  "Saturday: Seminar on Emerging Tech - 11:00AM, Project Lab - 2:00PM"
];

const eventsData = [
  "Workshop on Artificial Intelligence - 28 Sep 2025",
  "College Annual Tech Fest - 30 Sep 2025",
  "Hackathon: Code Warriors - 3 Oct 2025",
  "Guest Lecture on Quantum Computing - 5 Oct 2025",
  "Industrial Visit to Infosys Campus - 10 Oct 2025",
  "Seminar on Cybersecurity and Ethical Hacking - 14 Oct 2025",
  "AI Innovation Challenge: Build the Future - 18 Oct 2025",
  "National Robotics Championship - 22 Oct 2025"
];

const notificationsData = [
  "Submit DBMS Assignment 3 by 27 Sep 2025",
  "Operating Systems Lab canceled on 29 Sep 2025",
  "New lecture slides uploaded for Data Structures",
  "Mid-Semester Exams schedule released",
  "Reminder: Project Proposal submission by 6 Oct 2025",
  "Scholarship form deadline extended to 15 Oct 2025",
  "Results of Coding Contest announced on 20 Oct 2025",
  "Library books return deadline: 25 Oct 2025"
];

const scheduleData = [
  "Today: Machine Learning - Lab at 12:00PM",
  "Today: Web Development - Lecture at 3:00PM",
  "Tomorrow: Compiler Design - Lecture at 10:00AM",
  "Tomorrow: Cyber Security - Seminar at 1:00PM",
  "Tomorrow: Cloud Computing - Lab at 4:00PM",
  "Day After Tomorrow: Artificial Intelligence - Workshop at 11:00AM",
  "Day After Tomorrow: Data Analytics - Guest Lecture at 2:30PM",
  "Day After Tomorrow: Internet of Things - Lab at 5:00PM"
];

const calendarData = [
  "Mid-Term Exams: 10-15 Oct 2025",
  "Final Exams: 10-20 Dec 2025",
  "Winter Break: 21 Dec 2025 - 5 Jan 2026",
  "Resume of Classes: 6 Jan 2026",
  "Technical Seminar Week: 15-20 Jan 2026",
  "Mini Project Submission: 25 Feb 2026",
  "Cultural & Technical Fest: 10-12 Mar 2026",
  "Industrial Internship Period: 15 May - 30 Jun 2026",
  "New Semester Begins: 15 Jul 2026"
];

// Define these as empty arrays if you don't have data sources yet
const assignmentsData = [];
const noticesData = [];
const progressData = [];
const clubsData = [];
const quoteData = [];
const newsData = [];
const recommendationsData = [];

// Populate normal cards
function populateCard(id, data){
  const card = document.getElementById(id);
  if (card && data && Array.isArray(data)) {
    card.innerHTML += data.map(item => `<p>• ${item}</p>`).join('');
  }
}

populateCard("timetableCard", timetableData);
populateCard("eventsCard", eventsData);
populateCard("notificationsCard", notificationsData);
populateCard("scheduleCard", scheduleData);
populateCard("calendarCard", calendarData);
populateCard("assignmentsCard", assignmentsData);
populateCard("noticesCard", noticesData);
populateCard("progressCard", progressData);
populateCard("clubsCard", clubsData);
populateCard("quoteCard", quoteData);
populateCard("newsCard", newsData);
populateCard("recommendationsCard", recommendationsData);

// ===== Dynamic Teacher Posts =====
const studentAssignmentsList = document.getElementById("studentAssignmentsList");
const studentNoticesList = document.getElementById("studentNoticesList");

// Function to render assignments
function renderAssignments() {
  let assignments = JSON.parse(localStorage.getItem("assignments")) || [];
  if (studentAssignmentsList) {
    studentAssignmentsList.innerHTML = "";
    assignments.forEach(a => {
      const li = document.createElement("li");
      li.textContent = `${a.title} - Due: ${a.due}`;
      studentAssignmentsList.appendChild(li);
    });
  }
}

// Function to render notices
function renderNotices() {
  let notices = JSON.parse(localStorage.getItem("notices")) || [];
  if (studentNoticesList) {
    studentNoticesList.innerHTML = "";
    notices.forEach(n => {
      const li = document.createElement("li");
      li.textContent = n;
      studentNoticesList.appendChild(li);
    });
  }
}

// Initial render
renderAssignments();
renderNotices();

// ===== Real-time updates =====
window.addEventListener('storage', (event) => {
  if(event.key === "assignments") {
    renderAssignments();
    alert("New assignment posted by teacher!");
  }
  if(event.key === "notices") {
    renderNotices();
    alert("New notice posted by teacher!");
  }
});












const recommendations = [
  {
    title: "Introduction to Artificial Intelligence",
    link: "https://www.coursera.org/learn/introduction-to-ai",
    type: "Course"
  },
  {
    title: "Data Science Specialization",
    link: "https://www.coursera.org/specializations/jhu-data-science",
    type: "Course"
  },
  {
    title: "Machine Learning by Andrew Ng",
    link: "https://www.coursera.org/learn/machine-learning",
    type: "Course"
  },
  {
    title: "Stanford CS229: Machine Learning Materials",
    link: "https://see.stanford.edu/Course/CS229",
    type: "Resource"
  },
  {
    title: "HuggingFace LLM Tutorials",
    link: "https://huggingface.co/learn/nlp-course/",
    type: "Resource"
  },
  {
    title: "Deep Learning Specialization",
    link: "https://www.coursera.org/specializations/deep-learning",
    type: "Course"
  },
  {
    title: "Fast.ai Practical Deep Learning for Coders",
    link: "https://course.fast.ai/",
    type: "Course"
  },
  {
  title: "AI For Everyone by Andrew Ng",
  link: "https://www.coursera.org/learn/ai-for-everyone",
  type: "Course"
},
{
  title: "Deep Learning with PyTorch",
  link: "https://www.udacity.com/course/deep-learning-pytorch--ud188",
  type: "Course"
},
{
  title: "Natural Language Processing Specialization",
  link: "https://www.coursera.org/specializations/natural-language-processing",
  type: "Course"
},
{
  title: "Google Machine Learning Crash Course",
  link: "https://developers.google.com/machine-learning/crash-course",
  type: "Course"
},
{
  title: "Applied Data Science with Python Specialization",
  link: "https://www.coursera.org/specializations/data-science-python",
  type: "Course"
},
{
  title: "MIT 6.S191: Introduction to Deep Learning",
  link: "https://introduction-to-deep-learning.github.io/",
  type: "Resource"
},
{
  title: "Introduction to TensorFlow for Artificial Intelligence, Machine Learning, and Deep Learning",
  link: "https://www.coursera.org/learn/introduction-tensorflow",
  type: "Course"
},
{
  title: "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow Guide",
  link: "https://github.com/ageron/handson-ml2",
  type: "Resource"
},
{
  title: "CS50’s Introduction to Artificial Intelligence with Python",
  link: "https://cs50.harvard.edu/ai/",
  type: "Course"
},
{
  title: "Computer Vision Fundamentals",
  link: "https://www.udacity.com/course/computer-vision--ud810",
  type: "Course"
},
{
  title: "IBM Applied AI Professional Certificate",
  link: "https://www.coursera.org/professional-certificates/ibm-applied-ai",
  type: "Course"
},
{
  title: "Data Science MicroMasters (UC San Diego, edX)",
  link: "https://www.edx.org/micromasters/uc-san-diegox-data-science",
  type: "Course"
},
{
  title: "Kaggle Learn: Intro to Machine Learning",
  link: "https://www.kaggle.com/learn/intro-to-machine-learning",
  type: "Course"
},
{
  title: "Machine Learning Engineering for Production (MLOps) Specialization",
  link: "https://www.coursera.org/specializations/machine-learning-engineering-for-production-mlops",
  type: "Course"
},
{
  title: "Deep Reinforcement Learning Nanodegree",
  link: "https://www.udacity.com/course/deep-reinforcement-learning-nanodegree--nd893",
  type: "Course"
},
{
  title: "Introduction to Computer Vision with Python",
  link: "https://www.udacity.com/course/introduction-to-computer-vision--ud810",
  type: "Course"
},
{
  title: "Python Data Science Handbook by Jake VanderPlas",
  link: "https://jakevdp.github.io/PythonDataScienceHandbook/",
  type: "Resource"
},
{
  title: "Stanford CS231n: Convolutional Neural Networks",
  link: "https://cs231n.github.io/",
  type: "Resource"
},
{
  title: "DataCamp: Data Science for Everyone",
  link: "https://www.datacamp.com/courses/data-science-for-everyone",
  type: "Course"
},
{
  title: "Scikit-learn Official Documentation and Tutorials",
  link: "https://scikit-learn.org/stable/tutorial/index.html",
  type: "Resource"
},
{
  title: "Introduction to Data Science (Microsoft, edX)",
  link: "https://www.edx.org/course/introduction-to-data-science",
  type: "Course"
},
{
  title: "AI Product Manager Nanodegree",
  link: "https://www.udacity.com/course/ai-product-manager-nanodegree--nd088",
  type: "Course"
},
{
  title: "OpenAI Cookbook",
  link: "https://github.com/openai/openai-cookbook",
  type: "Resource"
},
{
  title: "Google AI Guides",
  link: "https://ai.google/education/",
  type: "Resource"
},
{
  title: "Reinforcement Learning Specialization",
  link: "https://www.coursera.org/specializations/reinforcement-learning",
  type: "Course"
},
{
  title: "UC Berkeley CS188: Introduction to Artificial Intelligence",
  link: "https://inst.eecs.berkeley.edu/~cs188/fa21/",
  type: "Resource"
},
{
  title: "PyTorch Official Tutorials",
  link: "https://pytorch.org/tutorials/",
  type: "Resource"
},
{
  title: "Elements of AI (University of Helsinki)",
  link: "https://www.elementsofai.com/",
  type: "Course"
},
{
  title: "Machine Learning Competition Solutions (Kaggle)",
  link: "https://www.kaggle.com/learn",
  type: "Resource"
},
{
  title: "Data Analysis with Python (freeCodeCamp)",
  link: "https://www.freecodecamp.org/learn/data-analysis-with-python/",
  type: "Course"
}




];

// Returns N random, non-repeating recommendations
function getRandomRecommendations(n = 15) {
  const shuffled = recommendations.sort(() => Math.random() - 0.5);
  return shuffled.slice(0, n);
}

function renderRecommendations() {
  const list = document.getElementById('recommendationList');
  list.innerHTML = '';
  const recs = getRandomRecommendations(15);
  recs.forEach(item => {
    const li = document.createElement('li');
    li.innerHTML = `<strong>${item.type}:</strong> <a href="${item.link}" target="_blank">${item.title}</a>`;
    list.appendChild(li);
  });
}

document.getElementById('refreshRecommendation').addEventListener('click', renderRecommendations);

// Initial render on dashboard load
window.addEventListener('DOMContentLoaded', renderRecommendations);


// ===== Student Clubs Modal Handling ===== 

document.querySelectorAll('.student-clubs .join-btn').forEach(function(btn){
  btn.onclick = function() {
    // Get club name from the card
    var clubName = btn.closest('.club-info').querySelector('h3').textContent;
    document.getElementById('clubNameInput').value = clubName;
    document.getElementById('clubJoinModal').style.display = 'block';
    document.getElementById('confirmationMsg').style.display = 'none';
    document.getElementById('joinClubForm').reset();
  }
});
// Close modal by clicking X
document.getElementById('closeModalBtn').onclick = function(){
  document.getElementById('clubJoinModal').style.display = 'none';
};
// Close modal by clicking outside the box
window.onclick = function(e){
  if(e.target === document.getElementById('clubJoinModal'))
    document.getElementById('clubJoinModal').style.display = 'none';
};
// Handle form submit
document.getElementById('joinClubForm').onsubmit = function(e){
  e.preventDefault();
  document.getElementById('confirmationMsg').style.display = 'block';
  setTimeout(function(){
    document.getElementById('clubJoinModal').style.display = 'none';
  }, 1800);
};



