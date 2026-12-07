const btn_theme = document.getElementById("btn_theme");

list_elements_to_change= [btn_theme,body]

let current_theme = "lightmode";

for (const element in list_elements_to_change) {
    element.body.classList.add("lightmode");
};

btn_theme.textContent = "🌙";

function change_theme() {
    if (current_theme === "lightmode") {

        current_theme = "darkmode";
        btn_theme.textContent = "☀️";

        for (const element in list_elements_to_change) {
            element.classList.remove("lightmode");
            element.classList.add("darkmode");
        };

    } else {
        btn_theme.textContent = "🌙";
        current_theme = "lightmode";

        for (const element in list_elements_to_change) {
            element.classList.remove("darkmode");
            element.classList.add("lightmode");
        };
    }
}

btn_theme.addEventListener("click", change_theme);