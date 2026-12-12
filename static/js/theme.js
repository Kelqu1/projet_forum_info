
let current_theme = localStorage.getItem("theme") || "lightmode";
const $elements_to_change = $("#btn_theme,body,html")

$("#btn_theme").textContent = "🌙";

if (current_theme === "darkmode") {
    $("#btn_theme").attr("aria-checked", "true");
    $elements_to_change.removeClass("lightmode");
    $elements_to_change.addClass("darkmode");
} else {
    $("#btn_theme").attr("aria-checked", "false");
    $elements_to_change.removeClass("darkmode");
    $elements_to_change.addClass("lightmode");
}

function change_theme() {
    if (current_theme === "lightmode") {

        current_theme = "darkmode";
        localStorage.setItem("theme", "darkmode");
        

        $("#btn_theme").attr("aria-checked", "true");
        $elements_to_change.removeClass("lightmode");
        $elements_to_change.addClass("darkmode");

    } else {
        current_theme = "lightmode";
        localStorage.setItem("theme", "lightmode");

        $("#btn_theme").attr("aria-checked", "false");
        $elements_to_change.removeClass("darkmode");
        $elements_to_change.addClass("lightmode");
    }
}

$("#btn_theme").on("click", change_theme);
window.addEventListener("load", () => {
    document.documentElement.classList.remove("no-transition");
});