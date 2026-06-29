// Main JavaScript for Python Practice Platform

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Add loading states to forms
    var forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function() {
            var submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>Loading...';
                submitBtn.disabled = true;
            }
        });
    });

    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Add keyboard shortcuts for code editor (if present)
    if (typeof editor !== 'undefined') {
        // Ctrl+Enter to run code
        editor.setOption("extraKeys", {
            "Ctrl-Enter": function(cm) {
                if (typeof runCode === 'function') {
                    runCode();
                }
            },
            "Ctrl-S": function(cm) {
                if (typeof submitCode === 'function') {
                    submitCode();
                }
            },
            "F11": function(cm) {
                cm.setOption("fullScreen", !cm.getOption("fullScreen"));
            },
            "Esc": function(cm) {
                if (cm.getOption("fullScreen")) cm.setOption("fullScreen", false);
            }
        });
    }
});

// Utility functions
function showNotification(message, type = 'info') {
    var alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    
    var container = document.querySelector('main .container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-hide after 5 seconds
        setTimeout(function() {
            var bsAlert = new bootstrap.Alert(alertDiv);
            bsAlert.close();
        }, 5000);
    }
}

function formatTime(seconds) {
    if (seconds < 60) {
        return seconds + 's';
    } else if (seconds < 3600) {
        return Math.floor(seconds / 60) + 'm ' + (seconds % 60) + 's';
    } else {
        return Math.floor(seconds / 3600) + 'h ' + Math.floor((seconds % 3600) / 60) + 'm';
    }
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showNotification('Copied to clipboard!', 'success');
    }).catch(function() {
        showNotification('Failed to copy to clipboard', 'danger');
    });
}

// Exercise-specific functions
function toggleHint() {
    var hintCollapse = document.getElementById('hintCollapse');
    if (hintCollapse) {
        var bsCollapse = new bootstrap.Collapse(hintCollapse, {
            toggle: true
        });
    }
}

function toggleSolution() {
    var solutionCollapse = document.getElementById('solutionCollapse');
    if (solutionCollapse) {
        var bsCollapse = new bootstrap.Collapse(solutionCollapse, {
            toggle: true
        });
    }
}

// Progress tracking
function updateProgress(completed, total) {
    var progressElement = document.querySelector('.progress-bar');
    if (progressElement) {
        var percentage = (completed / total) * 100;
        progressElement.style.width = percentage + '%';
        progressElement.textContent = percentage.toFixed(1) + '%';
        
        if (percentage === 100) {
            progressElement.classList.remove('bg-warning');
            progressElement.classList.add('bg-success');
        }
    }
}

// Theme toggle (if needed in future)
function toggleTheme() {
    var body = document.body;
    var currentTheme = body.getAttribute('data-theme');
    
    if (currentTheme === 'dark') {
        body.setAttribute('data-theme', 'light');
        localStorage.setItem('theme', 'light');
    } else {
        body.setAttribute('data-theme', 'dark');
        localStorage.setItem('theme', 'dark');
    }
}

// Load saved theme
function loadTheme() {
    var savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
        document.body.setAttribute('data-theme', savedTheme);
    }
}

// Initialize theme on page load
loadTheme();

// Add keyboard navigation for exercises
document.addEventListener('keydown', function(e) {
    // Alt + N for next exercise (if implemented)
    if (e.altKey && e.key === 'n') {
        e.preventDefault();
        var nextBtn = document.querySelector('[data-action="next"]');
        if (nextBtn) {
            nextBtn.click();
        }
    }
    
    // Alt + P for previous exercise (if implemented)
    if (e.altKey && e.key === 'p') {
        e.preventDefault();
        var prevBtn = document.querySelector('[data-action="previous"]');
        if (prevBtn) {
            prevBtn.click();
        }
    }
});

// Add confirmation for destructive actions
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// Export functions for global use
window.showNotification = showNotification;
window.formatTime = formatTime;
window.copyToClipboard = copyToClipboard;
window.toggleTheme = toggleTheme;
window.confirmAction = confirmAction;
