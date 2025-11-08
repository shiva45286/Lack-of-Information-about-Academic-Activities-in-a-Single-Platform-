const loginBtn = document.getElementById("loginBtn");
const loginBtn2 = document.getElementById("loginBtn2");
const pageContent = document.getElementById("pageContent");

function redirectToLogin(){
  pageContent.classList.add("fade-out");
  setTimeout(()=>window.location.href="login.html",800);
}

loginBtn?.addEventListener("click", redirectToLogin);
loginBtn2?.addEventListener("click", redirectToLogin);
