/* Lesson checkpoint interaction: the correct answer unlocks the next lesson.
   The default markup matches the Figma design; this only reacts to a choice. */
(function () {
  var page = document.querySelector("[data-ls-page]");
  if (!page) {
    return;
  }

  var next = page.querySelector("[data-ls-next]");
  var nextUrl = next ? next.getAttribute("data-ls-next-url") : null;
  var pill = page.querySelector("[data-ls-pill]");
  var count = page.querySelector("[data-ls-count]");
  var status = page.querySelector("[data-ls-status]");
  var note = page.querySelector("[data-ls-note]");
  var nextNote = page.querySelector("[data-ls-next-note]");

  function lock(message) {
    page.classList.remove("ls-page-complete");
    if (pill) pill.textContent = "Locked";
    if (count) count.textContent = "2 of 4 complete";
    if (status) status.textContent = "Required before Next";
    if (note) {
      note.textContent = message ||
        "Choose the sign family that tells you what to do instead of warning you about a hazard.";
    }
    if (nextNote) {
      nextNote.textContent = "Finish the reading and complete the checkpoint to unlock the next lesson.";
    }
    if (next) {
      next.textContent = "Next lesson locked";
      next.removeAttribute("href");
      next.setAttribute("aria-disabled", "true");
      next.classList.remove("ls-next-button-enabled");
    }
  }

  function unlock() {
    page.classList.add("ls-page-complete");
    if (pill) pill.textContent = "Unlocked";
    if (count) count.textContent = "3 of 4 complete";
    if (status) status.textContent = "Completed";
    if (note) note.textContent = "Correct - regulatory signs give an order you must obey.";
    if (nextNote) nextNote.textContent = "Checkpoint complete. Continue to the lesson quiz.";
    if (next) {
      next.textContent = "Continue to lesson quiz";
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
      if (input.value === "regulatory") {
        unlock();
      } else {
        lock("Not quite. Hint: red signs give orders you must obey.");
      }
    });
  });
})();
