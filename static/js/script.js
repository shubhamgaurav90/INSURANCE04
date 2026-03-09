/**
 * Insurance Charge Predictor - Frontend JavaScript
 * Handles form submission, API calls, and UI interactions
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('Page loaded, initializing predictor...');
    
    // Initialize the page
    fetchAndDisplayStats();
    setupFormSubmission();
});

/**
 * Setup form submission handler
 */
function setupFormSubmission() {
    const form = document.getElementById('predictionForm');
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        makePrediction();
    });
}

/**
 * Get form data and make prediction
 */
function makePrediction() {
    // Hide previous errors and results
    hideElement('errorMessage');
    hideElement('resultCard');
    
    // Show loading spinner
    showElement('loadingSpinner');
    
    // Collect form data - map form field names to model feature names
    const formData = {
        age: parseFloat(document.getElementById('age').value),
        gender: parseFloat(document.getElementById('sex').value),  // Map 'sex' form field to 'gender' feature
        bmi: parseFloat(document.getElementById('bmi').value),
        children: parseFloat(document.getElementById('children').value),
        smoker: parseFloat(document.getElementById('smoker').value),
        region: parseFloat(document.getElementById('region').value)
    };
    
    // Validate form data
    if (!validateFormData(formData)) {
        hideElement('loadingSpinner');
        showElement('errorMessage');
        document.getElementById('errorMessage').textContent = 'Please fill all fields with valid values.';
        return;
    }
    
    // Send request to backend
    fetch('/api/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
    })
    .then(response => response.json())
    .then(data => {
        hideElement('loadingSpinner');
        
        if (data.success) {
            displayPredictionResult(data);
        } else {
            showError(data.error || 'An error occurred during prediction.');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        hideElement('loadingSpinner');
        showError('Network error: ' + error.message);
    });
}

/**
 * Display prediction result
 */
function displayPredictionResult(data) {
    const resultCard = document.getElementById('resultCard');
    const predictionAmount = document.getElementById('predictionResult');
    const resultMessage = document.getElementById('resultMessage');
    
    // Format and display the prediction
    const charge = data.predicted_charges;
    predictionAmount.textContent = '$' + charge.toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
    
    // Generate message based on prediction
    let message = `Based on your information, your estimated annual insurance charge is $${charge.toFixed(2)}.`;
    
    // Add personalized insights
    const age = parseFloat(document.getElementById('age').value);
    const smoker = document.getElementById('smoker').value === '1';
    
    if (smoker) {
        message += ' ⚠️ Being a smoker significantly impacts insurance costs.';
    }
    
    if (age > 50) {
        message += ' Age is a major factor in insurance pricing.';
    }
    
    resultMessage.textContent = message;
    
    // Show result card
    showElement('resultCard');
}

/**
 * Show error message
 */
function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    errorDiv.textContent = message;
    showElement('errorMessage');
}

/**
 * Validate form data
 */
function validateFormData(data) {
    // Check if all fields are filled
    for (let key in data) {
        if (data[key] === '' || isNaN(data[key])) {
            return false;
        }
    }
    
    // Validate ranges
    if (data.age < 0 || data.age > 120) {
        showError('Age must be between 0 and 120.');
        return false;
    }
    
    if (data.bmi < 0 || data.bmi > 100) {
        showError('BMI must be between 0 and 100.');
        return false;
    }
    
    if (data.children < 0 || data.children > 10) {
        showError('Number of children must be between 0 and 10.');
        return false;
    }
    
    return true;
}

/**
 * Fetch and display dataset statistics
 */
function fetchAndDisplayStats() {
    fetch('/api/stats')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                displayStats(data.stats);
            } else {
                console.warn('Could not load stats:', data.error);
            }
        })
        .catch(error => {
            console.warn('Error fetching stats:', error);
        });
}

/**
 * Display statistics in the stats card
 */
function displayStats(stats) {
    document.getElementById('totalRecords').textContent = stats.total_records.toLocaleString();
    document.getElementById('avgCharge').textContent = '$' + stats.average_charge.toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
    document.getElementById('minCharge').textContent = '$' + stats.min_charge.toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
    document.getElementById('maxCharge').textContent = '$' + stats.max_charge.toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
    
    // Show stats card
    showElement('statsCard');
}

/**
 * Reset form for new prediction
 */
function resetForm() {
    document.getElementById('predictionForm').reset();
    hideElement('resultCard');
    hideElement('errorMessage');
    document.getElementById('age').focus();
}

/**
 * Utility function to show element
 */
function showElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.remove('hidden');
    }
}

/**
 * Utility function to hide element
 */
function hideElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.add('hidden');
    }
}

/**
 * Format currency value
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(value);
}
