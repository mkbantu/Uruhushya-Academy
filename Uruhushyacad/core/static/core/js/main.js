/**
 * Uruhushya Academy landing page interactions.
 * Keeps placeholder CTA links from causing abrupt page jumps.
 */
document.addEventListener('DOMContentLoaded', function () {
  var placeholderLinks = document.querySelectorAll('a[href="#start-learning"], a[href="#verify-certificate"]');

  placeholderLinks.forEach(function (link) {
    link.addEventListener('click', function (event) {
      var targetId = link.getAttribute('href');
      var target = targetId ? document.querySelector(targetId) : null;

      // If there is no on-page section for this placeholder, prevent the jump.
      if (!target) {
        event.preventDefault();
        link.classList.add('is-pressed');
        window.setTimeout(function () {
          link.classList.remove('is-pressed');
        }, 150);
      }
    });
  });
});
