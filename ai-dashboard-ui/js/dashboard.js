// Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Mobile menu toggle
    const menuToggle = document.querySelector('.menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    if (menuToggle) {
        menuToggle.addEventListener('click', function() {
            sidebar.classList.toggle('active');
        });
    }

    // Chart action buttons
    const chartActions = document.querySelectorAll('.chart-action');
    chartActions.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from siblings
            const parent = this.parentElement;
            parent.querySelectorAll('.chart-action').forEach(btn => {
                btn.classList.remove('active');
            });
            
            // Add active class to clicked button
            this.classList.add('active');
        });
    });

    // Notification badge animation
    const notificationBadge = document.querySelector('.notification-badge');
    if (notificationBadge) {
        setInterval(() => {
            notificationBadge.style.transform = 'scale(1.2)';
            setTimeout(() => {
                notificationBadge.style.transform = 'scale(1)';
            }, 300);
        }, 5000);
    }

    // Stat card animations
    const statCards = document.querySelectorAll('.stat-card');
    statCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });

    // Simulate live data updates
    function updateChartData() {
        // Update data points positions randomly
        const dataPoints = document.querySelectorAll('.data-point');
        dataPoints.forEach(point => {
            const newPosition = 20 + Math.random() * 60;
            point.style.top = `${newPosition}%`;
        });
        
        // Update bar heights
        const bars = document.querySelectorAll('.chart-bar');
        bars.forEach(bar => {
            const newHeight = 30 + Math.random() * 60;
            bar.style.height = `${newHeight}%`;
        });
    }
    
    // Update charts every 3 seconds
    setInterval(updateChartData, 3000);
    
    // Initial update
    setTimeout(updateChartData, 1000);

    // Search functionality
    const searchInput = document.querySelector('.search-input');
    if (searchInput) {
        searchInput.addEventListener('keyup', function(e) {
            if (e.key === 'Enter') {
                // Simulate search
                const searchTerm = this.value.trim();
                if (searchTerm) {
                    // Add search term to recent searches (simulated)
                    console.log(`Searching for: ${searchTerm}`);
                    
                    // Visual feedback
                    this.style.borderColor = '#00e5ff';
                    setTimeout(() => {
                        this.style.borderColor = '';
                    }, 1000);
                }
            }
        });
    }

    // User profile dropdown
    const userProfile = document.querySelector('.user-profile');
    if (userProfile) {
        userProfile.addEventListener('click', function() {
            // Toggle dropdown menu (would be implemented in a real app)
            console.log('User profile clicked');
        });
    }

    // Settings icon click
    const settingsIcon = document.querySelector('.settings-icon');
    if (settingsIcon) {
        settingsIcon.addEventListener('click', function() {
            // Open settings modal (would be implemented in a real app)
            console.log('Settings clicked');
        });
    }

    // Notification icon click
    const notificationIcon = document.querySelector('.notification-icon');
    if (notificationIcon) {
        notificationIcon.addEventListener('click', function() {
            // Show notifications panel (would be implemented in a real app)
            console.log('Notifications clicked');
        });
    }

    // Add subtle animations to dashboard elements
    const dashboardElements = document.querySelectorAll('.glass-card');
    dashboardElements.forEach((element, index) => {
        // Staggered entrance animation
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            element.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }, 200 * index);
    });
});