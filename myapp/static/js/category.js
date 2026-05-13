document.addEventListener('DOMContentLoaded', () => {
    const sidebarLinks = document.querySelectorAll('.sidebar-link');
    const loadingScreen = document.getElementById('loading-screen');
    const mainContent = document.querySelector('.main-content');

    // Function to show the loading screen
    const showLoadingScreen = () => {
        loadingScreen.style.visibility = 'visible';
        mainContent.style.visibility = 'hidden';
        setTimeout(() => {
            loadingScreen.style.visibility = 'hidden';
            mainContent.style.visibility = 'visible';
        }, 200); // Adjust delay as needed
    };

    // Update the active class based on the category in the URL
    const updateActiveClass = () => {
        const category = new URLSearchParams(window.location.search).get('category') || 'all';
        sidebarLinks.forEach(link => {
            link.classList.toggle('active', link.getAttribute('href').includes(category));
        });
    };

    // Listen for clicks to show the loading screen
    sidebarLinks.forEach(link => {
        link.addEventListener('click', showLoadingScreen);
    });

    // Set active class on page load
    updateActiveClass();
});
