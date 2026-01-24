 // Initialize Icons
        lucide.createIcons();

        // Toggle Mobile Menu
        const menuBtn = document.getElementById('menuBtn');
        const navLinks = document.getElementById('navLinks');

        menuBtn.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Toggle icon between menu and x
            const icon = navLinks.classList.contains('active') ? 'x' : 'menu';
            // Simple re-render of icon not needed with Lucide if not react, 
            // but for vanilla JS we can just leave it as menu or swap innerHTML if we wanted advanced behavior.
        });

        // Close menu when clicking a link
        document.querySelectorAll('.nav-links a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
            });
        });
    setTimeout(function() {
        let alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            alert.style.display = 'none';
        });
    }, 4000);