document.addEventListener("DOMContentLoaded", () => {
    const pfp = document.getElementById("pfp");
    const lienCreation = document.querySelector('header nav a[href="creation.html"]');
    const lienLogin = document.querySelector('header nav a[href="login.html"]');
    
    const registerForm = document.querySelector("#bloc_formulaire_inscription form");
    const loginForm = document.querySelector("#bloc_formulaire_conexion form");
    const logoutBtn = document.getElementById("btn-deconnexion");

    const utilisateurConnecte = JSON.parse(localStorage.getItem("utilisateurConnecte"));

    if (utilisateurConnecte) {
        if (pfp) pfp.style.display = "block";
        if (logoutBtn) logoutBtn.style.display = "inline-block"; // Affiche le bouton
        if (lienCreation) lienCreation.style.display = "none";
        if (lienLogin) lienLogin.style.display = "none";
    }  
    else {
    if (pfp) pfp.style.display = "none";
    if (logoutBtn) logoutBtn.style.display = "none"; // Cache le bouton
    if (lienCreation) lienCreation.style.display = "block";
    if (lienLogin) lienLogin.style.display = "block";
    }

    if (registerForm) {
        registerForm.addEventListener("submit", (event) => {
            event.preventDefault();

            const pseudo = document.getElementById("pseudo").value.trim();
            const email = document.getElementById("email").value.trim();
            const emailConfirm = document.getElementById("email_confirm").value.trim();
            const mdp = document.getElementById("mdp").value;
            const mdpConfirm = document.getElementById("mdp_confirm").value;

            if (email !== emailConfirm) {
                alert("Les deux adresses e-mail ne correspondent pas.");
                return;
            }
            if (mdp !== mdpConfirm) {
                alert("Les deux mots de passe ne correspondent pas.");
                return;
            }

            const comptes = JSON.parse(localStorage.getItem("comptes")) || [];

            const existeDeja = comptes.some(c => c.email === email || c.pseudo === pseudo);
            if (existeDeja) {
                alert("Ce pseudo ou cette adresse e-mail est déjà utilisé.");
                return;
            }

            const nouveauCompte = { pseudo, email, mdp };
            comptes.push(nouveauCompte);
            localStorage.setItem("comptes", JSON.stringify(comptes));

            alert("Compte créé avec succès ! Vous pouvez maintenant vous connecter.");
            window.location.href = "login.html";
        });
    }

    if (loginForm) {
        loginForm.addEventListener("submit", (event) => {
            event.preventDefault();

            const identifiant = loginForm.querySelector('input[name="nom"]').value.trim();
            const mdp = loginForm.querySelector('input[name="mdp"]').value;

            const comptes = JSON.parse(localStorage.getItem("comptes")) || [];

            const compteValide = comptes.find(
                c => (c.pseudo === identifiant || c.email === identifiant) && c.mdp === mdp
            );

            if (compteValide) {
                localStorage.setItem("utilisateurConnecte", JSON.stringify(compteValide));
                window.location.href = "index.html";
            } else {
                alert("Identifiant ou mot de passe incorrect.");
            }
        });
    }

    if (logoutBtn) {
        logoutBtn.addEventListener("click", (event) => {
            event.preventDefault();
            localStorage.removeItem("utilisateurConnecte");
            window.location.href = "index.html";
        });
    }
});