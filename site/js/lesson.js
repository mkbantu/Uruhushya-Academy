/* Lesson checkpoint interaction. All copy comes from the rendered page,
   which is populated from the database in the Django version. */
(function () {
  var articleSelect = document.querySelector("[data-ls-article-select]");
  if (articleSelect) {
    articleSelect.addEventListener("change", function () {
      if (articleSelect.value) {
        window.location.href = articleSelect.value;
      }
    });
  }

  var page = document.querySelector("[data-ls-page]");
  if (!page) {
    return;
  }

  var segments = Array.prototype.slice.call(
    page.querySelectorAll(".ls-progress-segment")
  );
  var initialSegments = segments.map(function (segment) {
    return segment.classList.contains("is-complete");
  });

  var next = page.querySelector("[data-ls-next]");
  var nextUrl = next ? next.getAttribute("data-ls-next-url") : null;
  var pill = page.querySelector("[data-ls-pill]");
  var count = page.querySelector("[data-ls-count]");
  var status = page.querySelector("[data-ls-status]");
  var note = page.querySelector("[data-ls-note]");
  var nextNote = page.querySelector("[data-ls-next-note]");

  var initial = {
    pill: pill && pill.textContent,
    count: count && count.textContent,
    status: status && status.textContent,
    note: note && note.textContent,
    nextNote: nextNote && nextNote.textContent,
    next: next && next.textContent,
  };

  function value(name, fallback) {
    return page.getAttribute(name) || fallback;
  }

  function lock(message) {
    page.classList.remove("ls-page-complete");
    segments.forEach(function (segment, index) {
      segment.classList.toggle("is-complete", initialSegments[index]);
    });
    if (pill) pill.textContent = initial.pill || value("data-ls-locked-label", "Locked");
    if (count) count.textContent = initial.count || "";
    if (status) status.textContent = initial.status || "";
    if (note) note.textContent = message || initial.note || "";
    if (nextNote) nextNote.textContent = initial.nextNote || "";
    if (next) {
      next.textContent = initial.next || value("data-ls-next-locked-label", "Next lesson locked");
      next.removeAttribute("href");
      next.setAttribute("aria-disabled", "true");
      next.classList.remove("ls-next-button-enabled");
    }
  }

  function unlock() {
    var done = parseInt(value("data-ls-progress-done", "0"), 10) + 1;
    var total = parseInt(value("data-ls-progress-total", "0"), 10);

    page.classList.add("ls-page-complete");
    var nextSegment = segments.filter(function (segment) {
      return !segment.classList.contains("is-complete");
    })[0];
    if (nextSegment) nextSegment.classList.add("is-complete");
    if (pill) pill.textContent = value("data-ls-unlocked-label", "Unlocked");
    if (count && total) {
      count.textContent =
        done + " " + value("data-ls-count-of", "of") + " " + total +
        " " + value("data-ls-count-complete", "complete");
    }
    if (status) status.textContent = value("data-ls-completed-status", "Completed");
    if (note) note.textContent = value("data-ls-success-note", initial.note || "");
    if (nextNote) nextNote.textContent = value("data-ls-next-unlocked-note", initial.nextNote || "");
    if (next) {
      next.textContent = value("data-ls-next-unlocked-label", "Continue to lesson quiz");
      if (nextUrl) next.setAttribute("href", nextUrl);
      next.setAttribute("aria-disabled", "false");
      next.classList.add("ls-next-button-enabled");
    }
  }

  var options = page.querySelectorAll('input[name="ls-checkpoint"]');
  Array.prototype.forEach.call(options, function (input) {
    input.addEventListener("change", function () {
      if (!input.checked) {
        return;
      }
      if (input.getAttribute("data-is-correct") === "true") {
        unlock();
      } else {
        lock(value("data-ls-error-note", "Not quite. Try again."));
      }
    });
  });
})();
