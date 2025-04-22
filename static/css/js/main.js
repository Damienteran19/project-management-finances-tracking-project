document.addEventListener('DOMContentLoaded', function() {
    // Dark mode initialization
    const darkModeToggle = document.getElementById('darkModeToggle');
    const htmlElement = document.documentElement;
  
    // Load saved preference
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    darkModeToggle.checked = isDarkMode;
    htmlElement.setAttribute('data-bs-theme', isDarkMode ? 'dark' : 'light');
  
    // Handle toggle changes
    darkModeToggle.addEventListener('change', function() {
        const isDark = this.checked;
        htmlElement.setAttribute('data-bs-theme', isDark ? 'dark' : 'light');
        localStorage.setItem('darkMode', isDark);
    });
  
    // // Handle flash messages auto-dismiss
    // const alerts = document.querySelectorAll('.alert');
    // alerts.forEach(alert => {
    //     setTimeout(() => {
    //         alert.classList.remove('show');
    //         setTimeout(() => alert.remove(), 150);
    //     }, 5000);
    // });
  
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
  });