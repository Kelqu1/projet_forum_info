$(document).ready(function () {
    let couleurSauvegardee = localStorage.getItem("couleur_profil");
    if (couleurSauvegardee) {
        $("#banniere").css("background-color", couleurSauvegardee);
        $(".profil_basic").css("background-color", couleurSauvegardee);
        $(".palette").removeClass("active");
        $('.palette[data-couleur="' + couleurSauvegardee + '"]').addClass("active");
    }
    $(document).on("click", ".palette", function () {
        $(".palette").removeClass("active");
        $(this).addClass("active");
    });
    $(document).on("click", "#sauvegarder_theme", function () {
        let couleurChoisie = $(".palette.active").attr("data-couleur");
        if (couleurChoisie) {
            localStorage.setItem("couleur_profil", couleurChoisie);
        }
    });
});