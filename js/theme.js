const btn_theme = document.getElementById("btn_theme");
let current_theme = "lightmode";
btn_theme.classList.add("lightmode");
document.body.classList.add("lightmode");
btn_theme.textContent = "🌙";

function change_theme() {
    if (current_theme === "lightmode") {
        current_theme = "darkmode";
        btn_theme.classList.remove("lightmode");
        btn_theme.classList.add("darkmode");
        document.body.classList.remove("lightmode");
        document.body.classList.add("darkmode");
        btn_theme.textContent = "☀️";
    } else {
        current_theme = "lightmode";
        btn_theme.classList.remove("darkmode");
        btn_theme.classList.add("lightmode");
        document.body.classList.remove("darkmode");
        document.body.classList.add("lightmode");
        btn_theme.textContent = "🌙";
    }
}

btn_theme.addEventListener("click", change_theme);