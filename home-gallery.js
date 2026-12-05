/* Le premier visuel reste visible lorsque JavaScript est désactivé. */
(function () {
  function initBiscuitGallery() {
    const gallery = document.querySelector(".biscuit-gallery");
    if (!gallery) return;
    const controls = gallery.querySelector(".biscuit-choices");
    if (!controls.hidden) return;
    const buttons = controls.querySelectorAll("button");
    const slides = gallery.querySelectorAll(".biscuit-slide");

    controls.addEventListener("click", event => {
      const choice = event.target.closest("button");
      if (!choice) return;
      const photoId = choice.getAttribute("aria-controls");
      slides.forEach(slide => { slide.hidden = slide.id !== photoId; });
      buttons.forEach(button => { button.setAttribute("aria-pressed", String(button === choice)); });
    });
    controls.hidden = false;
  }

  window.initBiscuitGallery = initBiscuitGallery;
  initBiscuitGallery();
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initBiscuitGallery, { once: true });
  }
})();
