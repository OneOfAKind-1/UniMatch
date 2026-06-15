/**
 * main.js — UniMatch SA
 * Global JavaScript utilities and enhancements.
 */

'use strict';

// ─────────────────────────────────────────────
// Navbar scroll effect
// ─────────────────────────────────────────────
(function () {
    const nav = document.getElementById('mainNav');
    if (!nav) return;

    window.addEventListener('scroll', function () {
        if (window.scrollY > 40) {
            nav.classList.add('nav-scrolled');
        } else {
            nav.classList.remove('nav-scrolled');
        }
    }, { passive: true });
})();

// ─────────────────────────────────────────────
// Auto-dismiss flash messages after 5 seconds
// ─────────────────────────────────────────────
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        const alerts = document.querySelectorAll('.alert.alert-dismissible');
        alerts.forEach(function (alert) {
            setTimeout(function () {
                const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
                if (bsAlert) bsAlert.close();
            }, 5000);
        });
    });
})();

// ─────────────────────────────────────────────
// Form submission loading state
// ─────────────────────────────────────────────
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        const form = document.getElementById('apsForm');
        const submitBtn = document.getElementById('submitBtn');

        if (form && submitBtn) {
            form.addEventListener('submit', function () {
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status"></span> Calculating...';
                submitBtn.disabled = true;
            });
        }
    });
})();

// ─────────────────────────────────────────────
// Smooth reveal animation on scroll
// ─────────────────────────────────────────────
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        if (!('IntersectionObserver' in window)) return;

        const cards = document.querySelectorAll('.step-card, .course-card, .uni-browse-card');

        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });

        cards.forEach(function (card) {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            card.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            observer.observe(card);
        });
    });
})();
