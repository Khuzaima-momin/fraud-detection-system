document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('fraudForm');
    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const spinner = submitBtn.querySelector('.spinner');
    const riskScoreElement = document.getElementById('riskScore');

    // 1. Show Loading State on Submit
    form.addEventListener('submit', () => {
        // Disable button to prevent double submission
        submitBtn.disabled = true;
        submitBtn.style.opacity = '0.8';
        
        // Toggle text and spinner
        btnText.style.visibility = 'hidden';
        spinner.classList.remove('hidden');
    });

    // 2. Color-code the risk percentage text on load if present
    if (riskScoreElement) {
        const scoreValue = parseFloat(riskScoreElement.textContent);
        if (scoreValue > 75) {
            riskScoreElement.style.color = '#ef4444'; // Red
        } else if (scoreValue > 30) {
            riskScoreElement.style.color = '#f59e0b'; // Amber/Yellow
        } else {
            riskScoreElement.style.color = '#10b981'; // Green
        }
    }

    // 3. Simple Form UX validation highlights
    const numericInputs = document.querySelectorAll('input[type="number"]');
    numericInputs.forEach(input => {
        input.addEventListener('blur', () => {
            if (input.value && parseFloat(input.value) < 0) {
                input.style.borderColor = '#ef4444';
            } else {
                input.style.borderColor = '';
            }
        });
    });
});