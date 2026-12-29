const overlay = document.querySelector(".hero-overlay");

if (overlay) {
    document.addEventListener("mousemove", (event) => {
        overlay.style.setProperty("--mouse-x", `${event.clientX}px`);
        overlay.style.setProperty("--mouse-y", `${event.clientY}px`);
    });
}

// AURORA 2027 COUNTDOWN

document.addEventListener("DOMContentLoaded", function () {

    const targetDate = new Date(
        "2027-02-05T00:00:00+05:30"
    ).getTime();

    const countdowns = [
        {
            container: ".hero-countdown",
            days: "days",
            hours: "hours",
            minutes: "minutes",
            seconds: "seconds"
        },
        {
            container: ".dashboard-countdown",
            days: "dashboard-days",
            hours: "dashboard-hours",
            minutes: "dashboard-minutes",
            seconds: "dashboard-seconds"
        }
    ];

    function updateCountdown() {

        const difference = targetDate - Date.now();

        countdowns.forEach(clock => {

            const container = document.querySelector(clock.container);

            if (!container) return;

            if (difference <= 0) {
                container.innerHTML = "<h2>AURORA IS HERE ✨</h2>";
                return;
            }

            const values = {
                days: Math.floor(difference / 86400000),
                hours: Math.floor((difference / 3600000) % 24),
                minutes: Math.floor((difference / 60000) % 60),
                seconds: Math.floor((difference / 1000) % 60)
            };

            document.getElementById(clock.days).textContent =
                String(values.days).padStart(2, "0");

            document.getElementById(clock.hours).textContent =
                String(values.hours).padStart(2, "0");

            document.getElementById(clock.minutes).textContent =
                String(values.minutes).padStart(2, "0");

            document.getElementById(clock.seconds).textContent =
                String(values.seconds).padStart(2, "0");

        });
    }

    updateCountdown();
    setInterval(updateCountdown, 1000);

});


// AURORA THEME TOGGLE

document.addEventListener("DOMContentLoaded", function () {

    const themeToggle = document.getElementById("themeToggle");

    if (!themeToggle) return;

    const savedTheme = localStorage.getItem("aurora-theme") || "dark";

    function applyTheme(theme) {

        document.documentElement.setAttribute("data-theme", theme);

        themeToggle.textContent = theme === "dark" ? "☀️" : "🌙";

        themeToggle.setAttribute(
            "aria-label",
            theme === "dark" ? "Switch to light mode" : "Switch to dark mode"
        );

        localStorage.setItem("aurora-theme", theme);
    }

    applyTheme(savedTheme);

    themeToggle.addEventListener("click", function () {

        const currentTheme =
            document.documentElement.getAttribute("data-theme");

        applyTheme(currentTheme === "dark" ? "light" : "dark");

    });

});