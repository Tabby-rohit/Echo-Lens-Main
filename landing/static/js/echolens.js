/* Echolens Landing Page Interactions
   Handles the Flask-backed campus access form submission cleanly with validation,
   without modifying or interfering with assets/system.js or assets/motion/motion.js. */

document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("[data-echolens-form]");
  if (!form) return;

  const statusEl = form.querySelector("[data-form-status]");
  const sentMsg = form.getAttribute("data-sent") || "";

  // When system.js manages form.form, mirror sent state onto statusEl without double-submitting.
  if (form.classList.contains("form")) {
    if (statusEl) {
      const syncSent = () => {
        if (sentMsg && statusEl.textContent.trim() === sentMsg) {
          statusEl.setAttribute("data-sent", "true");
        } else {
          statusEl.removeAttribute("data-sent");
        }
      };
      const obs = new MutationObserver(syncSent);
      obs.observe(statusEl, { childList: true, characterData: true, subtree: true });
    }
    return;
  }

  const submitBtn = form.querySelector('button[type="submit"]');
  const endpoint = form.getAttribute("data-endpoint") || form.getAttribute("action");

  function clearErrors() {
    form.querySelectorAll("[aria-invalid='true']").forEach((input) => {
      input.removeAttribute("aria-invalid");
    });
    form.querySelectorAll(".field__error").forEach((err) => {
      err.hidden = true;
    });
    if (statusEl) {
      statusEl.textContent = "";
      statusEl.removeAttribute("data-sent");
    }
  }

  function showFieldError(name, message) {
    const input = form.querySelector(`[name="${name}"]`);
    if (!input) return null;
    input.setAttribute("aria-invalid", "true");
    const errId = input.getAttribute("aria-describedby");
    const errEl = errId ? document.getElementById(errId) : null;
    if (errEl) {
      if (message) errEl.textContent = message;
      errEl.hidden = false;
    }
    return input;
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();

    const name = (form.elements.namedItem("name")?.value || "").trim();
    const email = (form.elements.namedItem("email")?.value || "").trim();
    const institution = (form.elements.namedItem("institution")?.value || "").trim();
    const cohort_size = (form.elements.namedItem("cohort_size")?.value || "").trim();

    const missing = [];
    if (!name) missing.push(["name", "Write your full name."]);
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
      missing.push(["email", "Write an email address with an @, like faculty@university.edu."]);
    }
    if (!institution) missing.push(["institution", "Write your department or campus name."]);

    if (missing.length > 0) {
      let firstInvalid = null;
      for (const [field, msg] of missing) {
        const el = showFieldError(field, msg);
        if (!firstInvalid) firstInvalid = el;
      }
      if (statusEl) {
        statusEl.textContent = `${missing.length} field${missing.length > 1 ? "s need" : " needs"} attention.`;
      }
      firstInvalid?.focus();
      return;
    }

    if (submitBtn) submitBtn.disabled = true;
    const sendingTimer = window.setTimeout(() => {
      if (statusEl) statusEl.textContent = "Sending";
    }, 300);

    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, institution, cohort_size }),
      });
      window.clearTimeout(sendingTimer);

      const data = await response.json();
      if (!response.ok || !data.ok) {
        if (data.errors) {
          let firstInvalid = null;
          for (const [field, msg] of Object.entries(data.errors)) {
            const el = showFieldError(field, msg);
            if (!firstInvalid) firstInvalid = el;
          }
          firstInvalid?.focus();
        }
        if (statusEl) {
          statusEl.textContent = data.message || "Could not send request. Check your details.";
        }
        return;
      }

      if (statusEl) {
        statusEl.setAttribute("data-sent", "true");
        statusEl.textContent = data.message || form.getAttribute("data-sent");
      }
      form.reset();
    } catch {
      window.clearTimeout(sendingTimer);
      if (statusEl) {
        statusEl.textContent = "Server did not respond. Confirm Flask is running and try again.";
      }
    } finally {
      if (submitBtn) submitBtn.disabled = false;
    }
  });
});
