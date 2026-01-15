// Welcome message when dashboard loads
window.onload = function () {
    console.log("1RIVET Git Dashboard Loaded");
};

// Save Version Button
document.querySelector(".action-btn").addEventListener("click", function () {
    alert("✅ Version saved successfully!\n(Git commit will be automated here)");
});

// Upload to Cloud Button
document.querySelectorAll(".action-btn")[1].addEventListener("click", function () {
    alert("☁️ Uploaded to cloud successfully!\n(Git push will be automated here)");
});

// New Feature Button
document.querySelectorAll(".action-btn")[2].addEventListener("click", function () {
    let featureName = prompt("Enter feature name:");
    if (featureName) {
        alert("🌱 Feature '" + featureName + "' created!\n(Git branch will be automated here)");
    }
});

// Undo Last Change Button
document.querySelector(".danger").addEventListener("click", function () {
    let confirmUndo = confirm("Are you sure you want to undo the last change?");
    if (confirmUndo) {
        alert("⏪ Last change undone safely!\n(Git revert will be automated here)");
    }
});
