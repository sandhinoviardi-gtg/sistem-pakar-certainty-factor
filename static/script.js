document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("diagnosisForm");
    const checkboxes = document.querySelectorAll(".gejala-checkbox");
    const gejalaCount = document.getElementById("gejalaCount");
    const btnDiagnosa = document.getElementById("btnDiagnosa");
    const btnReset = document.getElementById("btnReset");
    const loadingSpinner = document.getElementById("loadingSpinner");
    const themeBtn = document.getElementById("themeBtn");

    function updateGejalaCount() {
        const checked = document.querySelectorAll(".gejala-checkbox:checked").length;
        if (gejalaCount) {
            gejalaCount.textContent = checked + " dipilih";
        }
    }

    checkboxes.forEach(function (cb) {
        cb.addEventListener("change", updateGejalaCount);
    });
    updateGejalaCount();

    form.addEventListener("submit", function (e) {
        const checked = document.querySelectorAll(".gejala-checkbox:checked");
        if (checked.length === 0) {
            e.preventDefault();
            alert("Silakan pilih minimal satu gejala terlebih dahulu.");
            return;
        }
        loadingSpinner.classList.remove("d-none");
        btnDiagnosa.disabled = true;
        btnDiagnosa.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Memproses...';
    });

    btnReset.addEventListener("click", function (e) {
        e.preventDefault();
        checkboxes.forEach(function (cb) {
            cb.checked = false;
        });
        document.querySelectorAll(".cf-select").forEach(function (sel) {
            sel.value = "yakin";
        });
        updateGejalaCount();
        window.scrollTo({ top: 0, behavior: "smooth" });
    });

    const html = document.documentElement;
    function toggleTheme() {
        const current = html.getAttribute("data-bs-theme");
        const next = current === "dark" ? "light" : "dark";
        html.setAttribute("data-bs-theme", next);
        const icon = themeBtn.querySelector("i");
        icon.className = next === "dark" ? "bi bi-moon-fill" : "bi bi-sun-fill";
        localStorage.setItem("theme", next);
    }

    const savedTheme = localStorage.getItem("theme");
    if (savedTheme) {
        html.setAttribute("data-bs-theme", savedTheme);
        const icon = themeBtn.querySelector("i");
        icon.className = savedTheme === "dark" ? "bi bi-moon-fill" : "bi bi-sun-fill";
    }

    if (themeBtn) {
        themeBtn.addEventListener("click", toggleTheme);
    }

    checkboxes.forEach(function (cb) {
        cb.addEventListener("change", function () {
            const row = this.closest(".gejala-item");
            if (this.checked && row) {
                const select = row.querySelector(".cf-select");
                if (select) select.focus();
            }
        });
    });
});
