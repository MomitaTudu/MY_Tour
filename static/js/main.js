(function () {
    "use strict";

    function showModal(modalId) {
        var modal = document.getElementById(modalId);
        if (!modal) return;
        modal.scrollTop = 0;
        var panel = modal.querySelector(".mytour-registration-popup");
        if (panel) panel.scrollTop = 0;
        modal.style.display = modalId === "registerModal" ? "flex" : "block";
        document.body.classList.add("mytour-modal-open");
        var firstInput = modal.querySelector("input:not([type=hidden])");
        if (firstInput) firstInput.focus();
    }

    function hideModal(modalId) {
        var modal = document.getElementById(modalId);
        if (!modal) return;
        modal.style.display = "none";
        modal.scrollTop = 0;
        var anotherModalIsOpen = Array.from(document.querySelectorAll(".mytour-popup-overlay")).some(function (openModal) {
            return openModal !== modal && openModal.style.display !== "none";
        });
        if (!anotherModalIsOpen) document.body.classList.remove("mytour-modal-open");
        var panel = modal.querySelector(".mytour-registration-popup");
        if (panel) panel.scrollTop = 0;
    }

    document.addEventListener("click", function (event) {
        var opener = event.target.closest(".js-open-modal");
        if (opener) {
            showModal(opener.getAttribute("data-modal-id"));
            return;
        }

        var closer = event.target.closest(".js-close-modal");
        if (closer) {
            hideModal(closer.getAttribute("data-modal-id"));
            return;
        }

        var switcher = event.target.closest(".js-switch-modal");
        if (switcher) {
            event.preventDefault();
            hideModal(switcher.getAttribute("data-close-modal-id"));
            showModal(switcher.getAttribute("data-open-modal-id"));
            return;
        }

        if (event.target.classList.contains("mytour-popup-overlay")) {
            hideModal(event.target.id);
        }

        var toggler = event.target.closest("[data-mytour-toggle]");
        if (!toggler) return;
        var kind = toggler.getAttribute("data-mytour-toggle");

        if (kind === "collapse") {
            var target = document.querySelector(toggler.getAttribute("data-mytour-target"));
            if (!target) return;
            event.preventDefault();
            if (toggler.closest(".u-navbar")) {
                target.classList.toggle("u-show");
                toggler.setAttribute("aria-expanded", target.classList.contains("u-show"));
            } else {
                var parentSelector = target.getAttribute("data-mytour-parent");
                if (parentSelector) {
                    var parent = document.querySelector(parentSelector);
                    if (parent) parent.querySelectorAll(".u-collapse.u-show").forEach(function (openPanel) {
                        if (openPanel !== target) {
                            openPanel.classList.remove("u-show");
                            var openButton = parent.querySelector('[data-mytour-target="#' + openPanel.id + '"]');
                            if (openButton) {
                                openButton.classList.add("collapsed");
                                openButton.setAttribute("aria-expanded", "false");
                            }
                        }
                    });
                }
                target.classList.toggle("u-show");
                toggler.classList.toggle("collapsed", !target.classList.contains("u-show"));
                toggler.setAttribute("aria-expanded", target.classList.contains("u-show"));
            }
            return;
        }

        if (kind === "dropdown") {
            event.preventDefault();
            var dropdown = toggler.closest(".u-dropdown");
            if (!dropdown) return;
            var shouldOpen = !dropdown.classList.contains("u-open");
            document.querySelectorAll(".u-dropdown.u-open").forEach(function (openDropdown) {
                openDropdown.classList.remove("u-open");
                var openToggle = openDropdown.querySelector("[data-mytour-toggle=dropdown]");
                if (openToggle) openToggle.setAttribute("aria-expanded", "false");
            });
            dropdown.classList.toggle("u-open", shouldOpen);
            toggler.setAttribute("aria-expanded", shouldOpen);
            return;
        }

        if (kind === "carousel") {
            event.preventDefault();
            moveCarousel(document.querySelector(toggler.getAttribute("href")), toggler.getAttribute("data-mytour-slide"));
        }
    });

    document.addEventListener("click", function (event) {
        if (!event.target.closest(".u-dropdown")) {
            document.querySelectorAll(".u-dropdown.u-open").forEach(function (dropdown) {
                dropdown.classList.remove("u-open");
                var toggle = dropdown.querySelector("[data-mytour-toggle=dropdown]");
                if (toggle) toggle.setAttribute("aria-expanded", "false");
            });
        }
        var confirmation = event.target.closest("[data-confirm]");
        if (confirmation && !window.confirm(confirmation.getAttribute("data-confirm"))) {
            event.preventDefault();
        }
    });

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape") {
            document.querySelectorAll(".mytour-popup-overlay").forEach(function (modal) {
                if (modal.style.display !== "none") hideModal(modal.id);
            });
            document.querySelectorAll(".u-dropdown.u-open").forEach(function (dropdown) {
                dropdown.classList.remove("u-open");
            });
        }
    });

    var autoOpenModal = document.querySelector(".js-auto-open-modal");
    if (autoOpenModal) showModal(autoOpenModal.getAttribute("data-modal-id"));

    var destinationSelect = document.getElementById("id_destination");
    var packageSelect = document.getElementById("id_tour_name");
    var packagesData = document.getElementById("booking-packages-by-destination");
    if (destinationSelect && packageSelect && packagesData) {
        var packagesByDestination = JSON.parse(packagesData.textContent);
        function updatePackages() {
            var selectedPackage = packageSelect.value;
            var packages = packagesByDestination[destinationSelect.value] || [];
            packageSelect.replaceChildren(new Option(packages.length ? "Select a tour package" : "Select a destination first", ""));
            packages.forEach(function (packageName) { packageSelect.add(new Option(packageName, packageName)); });
            if (packages.includes(selectedPackage)) packageSelect.value = selectedPackage;
            packageSelect.disabled = packages.length === 0;
        }
        destinationSelect.addEventListener("change", updatePackages);
        updatePackages();
    }

    function moveCarousel(carousel, direction) {
        if (!carousel) return;
        var slides = Array.from(carousel.querySelectorAll(".u-carousel-item"));
        if (slides.length < 2) return;
        var current = Math.max(0, slides.findIndex(function (slide) { return slide.classList.contains("u-active"); }));
        var next = direction === "prev" ? (current - 1 + slides.length) % slides.length : (current + 1) % slides.length;
        slides[current].classList.remove("u-active");
        slides[next].classList.add("u-active");
        if (carousel.id === "header-carousel") {
            var heroSection = carousel.closest(".mytour-home-hero-section");
            if (heroSection) {
                heroSection.classList.toggle("mytour-home-hero-section--first", next === 0);
                heroSection.classList.toggle("mytour-home-hero-section--second", next === 1);
            }
        }
    }

    var carousel = document.getElementById("header-carousel");
    var carouselTimer;
    function startCarousel() {
        if (!carousel || document.hidden || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
        window.clearInterval(carouselTimer);
        carouselTimer = window.setInterval(function () { moveCarousel(carousel, "next"); }, 4000);
    }
    if (carousel) {
        carousel.addEventListener("mouseenter", function () { window.clearInterval(carouselTimer); });
        carousel.addEventListener("mouseleave", startCarousel);
        document.addEventListener("visibilitychange", startCarousel);
        startCarousel();
    }

    var backToTop = document.querySelector(".mytour-back-to-top");
    function updateBackToTop() {
        if (backToTop) backToTop.style.display = window.scrollY > 100 ? "flex" : "none";
    }
    window.addEventListener("scroll", updateBackToTop, {passive:true});
    updateBackToTop();
    if (backToTop) backToTop.addEventListener("click", function (event) {
        event.preventDefault();
        window.scrollTo({top:0, behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
    });
})();
