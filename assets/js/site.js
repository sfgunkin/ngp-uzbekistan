/* Site-specific behavior (kept separate from the vendored theme main.js). */

(function () {
    var btn = document.querySelector('.back_to_top');
    if (!btn) return;
    window.addEventListener('scroll', function () {
        btn.classList.toggle('visible', window.scrollY > 600);
    }, { passive: true });
    btn.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
})();
