(function () {
    'use strict';

    var THEME_KEY = 'uk_theme';

    function applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        try {
            localStorage.setItem(THEME_KEY, theme);
        } catch (e) {}

        var toggle = document.getElementById('themeToggle');
        if (toggle) {
            var toDarkLabel = toggle.getAttribute('data-label-dark') || 'Dark';
            var toLightLabel = toggle.getAttribute('data-label-light') || 'Light';
            var isDark = theme === 'dark';
            toggle.setAttribute('aria-pressed', isDark ? 'true' : 'false');
            toggle.setAttribute('title', isDark ? toLightLabel : toDarkLabel);
            var textSpan = toggle.querySelector('[data-theme-text]');
            if (textSpan) {
                textSpan.textContent = isDark ? '☀' : '☾';
            }
        }
    }

    document.addEventListener('DOMContentLoaded', function () {
        var current = document.documentElement.getAttribute('data-theme') || 'light';
        applyTheme(current);

        var themeToggle = document.getElementById('themeToggle');
        if (themeToggle) {
            themeToggle.addEventListener('click', function () {
                var active = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
                applyTheme(active === 'dark' ? 'light' : 'dark');
            });
        }

        var menuToggle = document.getElementById('menuToggle');
        var siteNav = document.getElementById('siteNav');
        if (menuToggle && siteNav) {
            menuToggle.addEventListener('click', function () {
                var expanded = menuToggle.getAttribute('aria-expanded') === 'true';
                menuToggle.setAttribute('aria-expanded', expanded ? 'false' : 'true');
                siteNav.classList.toggle('is-open', !expanded);
            });
        }

        var copyBtn = document.getElementById('copyEmailBtn');
        if (copyBtn) {
            copyBtn.addEventListener('click', function () {
                var email = copyBtn.getAttribute('data-email');
                var defaultText = copyBtn.getAttribute('data-default') || copyBtn.textContent;
                var copiedText = copyBtn.getAttribute('data-copied') || 'Copied';
                if (!email) return;

                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(email).then(function () {
                        copyBtn.textContent = copiedText;
                        setTimeout(function () {
                            copyBtn.textContent = defaultText;
                        }, 1800);
                    });
                }
            });
        }
    });
})();
