$(document).ready(function() {
    function changerLangue(langue) {
        $.getJSON(`${LANG_PATH}${langue}.json`, function(trad) {
            $('[data-langue]').each(function() {
                const texte = $(this).data('langue').split('.').reduce((obj, cle) => obj?.[cle], trad);
                if (!texte) return;
                
                if ($(this).is('input[type="submit"]')) $(this).val(texte);
                else if ($(this).is('input, textarea')) $(this).attr('placeholder', texte);
                else $(this).text(texte);
            });
            localStorage.setItem('forum_lang', langue);
        });
    }

    const lang = localStorage.getItem('forum_lang') || 'fr';
    $('#language-select').val(lang).on('change', e => changerLangue(e.target.value));
    changerLangue(lang);
});