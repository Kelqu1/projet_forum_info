document.addEventListener('DOMContentLoaded', () => {
    const konamiCode = [
        'ArrowUp', 'ArrowUp',
        'ArrowDown', 'ArrowDown',
        'ArrowLeft', 'ArrowRight',
        'ArrowLeft', 'ArrowRight',
        'b', 'a'
    ];
    let currentIndex = 0;

    document.addEventListener('keydown', (event) => {
        // Éviter de déclencher l'easter egg quand l'utilisateur écrit un message
        const tag = event.target.tagName.toLowerCase();
        if (tag === 'input' || tag === 'textarea' || event.target.isContentEditable) {
            return;
        }

        // Normaliser la touche (gérer les majuscules pour B et A)
        const key = event.key.length === 1 ? event.key.toLowerCase() : event.key;

        if (key === konamiCode[currentIndex]) {
            currentIndex++;
            if (currentIndex === konamiCode.length) {
                triggerEasterEgg();
                currentIndex = 0; // Réinitialiser pour pouvoir le refaire
            }
        } else {
            // Si la touche est mauvaise, vérifier si c'est le début d'une nouvelle séquence
            currentIndex = (key === konamiCode[0]) ? 1 : 0;
        }
    });

    function triggerEasterEgg() {
        document.body.classList.toggle('konami-mode');
        alert('🎮 Konami Code activé ! Mode rétro débloqué.');
    }
});