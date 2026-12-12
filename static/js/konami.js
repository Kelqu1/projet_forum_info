if(sessionStorage.getItem('konamiMode') === 'active') {
    document.documentElement.classList.add('konami-mode');
}

document.addEventListener('DOMContentLoaded', () => {
    const konamiCode = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
    let currentIndex = 0;

    document.addEventListener('keydown', (event) => {
        const tag = event.target.tagName.toLowerCase();
        if(tag === 'input' || tag === 'textarea') {
            return;
        }
        
        const key = event.key.length === 1 ? event.key.toLowerCase() : event.key;
        if(key === konamiCode[currentIndex]) {
            currentIndex++;
            if(currentIndex === konamiCode.length) {
                triggerEasterEgg();
                currentIndex = 0;
            }
        }
        else {
            currentIndex = (key === konamiCode[0]) ? 1 : 0;
        }
    });

    function triggerEasterEgg() {
        const isActive = document.documentElement.classList.toggle('konami-mode');
        if(isActive) {
            sessionStorage.setItem('konamiMode', 'active');
            alert('🎮 Konami Code activé ! Mode rétro débloqué.');
            document.documentElement.classList.add('konami-roll');
            document.body.addEventListener('animationend', () => {
                document.documentElement.classList.remove('konami-roll');
            }, { once: true });
        }
        else {
            sessionStorage.removeItem('konamiMode');
            alert('Mode normal rétabli.');
        }
    }
});