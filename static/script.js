// static/script.js

document.addEventListener("DOMContentLoaded", function () {

    // ===============================
    // Predict Form Submit
    // ===============================
    const predictForm = document.getElementById("predictForm");

    if (predictForm) {
        predictForm.addEventListener("submit", function (e) {
            e.preventDefault();

            const glucose = document.getElementById("glucose").value;
            const bp = document.getElementById("bp").value;
            const bmi = document.getElementById("bmi").value;
            const age = document.getElementById("age").value;

            // Simple Demo Risk Logic
            let score = 0;

            if (glucose > 120) score += 30;
            if (bp > 80) score += 20;
            if (bmi > 25) score += 25;
            if (age > 40) score += 25;

            if (score > 100) score = 100;

            localStorage.setItem("riskScore", score);
            localStorage.setItem("glucose", glucose);
            localStorage.setItem("bp", bp);
            localStorage.setItem("bmi", bmi);
            localStorage.setItem("age", age);

            window.location.href = "/result";
        });
    }

    // ===============================
    // Result Page Data Show
    // ===============================
    const riskCircle = document.getElementById("riskCircle");

    if (riskCircle) {
        let score = localStorage.getItem("riskScore") || 65;

        document.getElementById("scoreText").innerText = score + "%";

        riskCircle.style.background =
            `conic-gradient(orange ${score}%, #ddd ${score}%)`;

        let riskLevel = "Low Risk";
        let color = "green";

        if (score >= 30 && score < 70) {
            riskLevel = "Moderate Risk";
            color = "orange";
        }

        if (score >= 70) {
            riskLevel = "High Risk";
            color = "red";
        }

        const level = document.getElementById("riskLevel");
        if (level) {
            level.innerText = riskLevel;
            level.style.color = color;
        }

        const glucose = localStorage.getItem("glucose");
        const bp = localStorage.getItem("bp");
        const bmi = localStorage.getItem("bmi");

        if (document.getElementById("showGlucose"))
            document.getElementById("showGlucose").innerText = glucose;

        if (document.getElementById("showBP"))
            document.getElementById("showBP").innerText = bp;

        if (document.getElementById("showBMI"))
            document.getElementById("showBMI").innerText = bmi;
    }

    // ===============================
    // Login Validation
    // ===============================
    const loginBtn = document.getElementById("loginBtn");

    if (loginBtn) {
        loginBtn.addEventListener("click", function () {
            alert("Login Successful!");
            window.location.href = "/";
        });
    }

    // ===============================
    // Register Validation
    // ===============================
    const registerBtn = document.getElementById("registerBtn");

    if (registerBtn) {
        registerBtn.addEventListener("click", function () {
            alert("Account Created Successfully!");
            window.location.href = "/login";
        });
    }

});