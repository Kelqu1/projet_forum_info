
let current_theme = "lightmode";
const $elements_to_change = $("#btn_theme,body,footer")

$("#btn_theme").textContent = "🌙";
$elements_to_change.addClass("lightmode");

function change_theme() {
    if (current_theme === "lightmode") {
        $("#btn_theme").text("☀️");
        current_theme = "darkmode";

        $elements_to_change.removeClass("lightmode");
        $elements_to_change.addClass("darkmode");

    } else {
        $("#btn_theme").text("🌙");
        current_theme = "lightmode";

        $elements_to_change.removeClass("darkmode");
        $elements_to_change.addClass("lightmode");
    }
}

btn_theme.addEventListener("click", change_theme);