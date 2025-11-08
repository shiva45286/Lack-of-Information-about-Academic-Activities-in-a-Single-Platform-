const loginContainer = document.getElementById("loginContainer");
const showSignup = document.getElementById("showSignup");
const showLogin = document.getElementById("showLogin");

// Toggle login/signup
showSignup?.addEventListener("click", e=>{
  e.preventDefault();
  loginContainer.classList.add("signup-mode");
});
showLogin?.addEventListener("click", e=>{
  e.preventDefault();
  loginContainer.classList.remove("signup-mode");
});

// SIGNUP
// SIGNUP
document.getElementById("signupForm")?.addEventListener("submit", function(e){
  e.preventDefault();
  
  let name = this.querySelector('input[type="text"]').value;
  let email = this.querySelector('input[type="email"]').value;
  let password = this.querySelector('input[type="password"]').value;
  const role = prompt("Enter role: student / teacher / admin").toLowerCase();

  // Restrict teacher email to official domain
  if(role === "teacher" && !email.endsWith("@mitadt.university.edu.in")){
    alert("Teacher email must be like: name@mitadt.university.edu.in");
    return;
  }

  let users = JSON.parse(localStorage.getItem("users")) || [];
  if(users.some(u => u.email === email)){
    alert("Email already registered. Please login.");
    loginContainer.classList.remove("signup-mode");
    return;
  }

  users.push({name, email, password, role});
  localStorage.setItem("users", JSON.stringify(users));
  alert("Signup successful! Please login.");
  loginContainer.classList.remove("signup-mode");
});

// LOGIN
document.getElementById("loginForm")?.addEventListener("submit", function(e){
  e.preventDefault();
  const role = document.getElementById("roleSelect").value;
  let email = this.querySelector('input[type="email"]').value;
  let password = this.querySelector('input[type="password"]').value;

  // For teacher, check email domain
  if(role === "teacher" && !email.endsWith("@mitadt.university.edu.in")){
    alert("Only official teacher emails are allowed to login.");
    return;
  }

  let users = JSON.parse(localStorage.getItem("users")) || [];
  let validUser = users.find(u => u.email === email && u.password === password && u.role === role);

  if(validUser){
    alert(`Welcome, ${validUser.name}!`);
    if(role === "student") window.location.href = "dashboard_student.html";
    if(role === "teacher") window.location.href = "dashboard_teacher.html";
    if(role === "admin") window.location.href = "dashboard_admin.html";
  } else {
    alert("Invalid credentials or role!");
  }
});
