function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    let icon = document.getElementById("mode-toggle");
    icon.textContent = document.body.classList.contains('dark-mode') ? '    ' : 'Light Mode🌞';
}

document.querySelector(".navbar-brand").addEventListener("click", () => {
    document.querySelector(".navbar-menu").classList.toggle("active");
});