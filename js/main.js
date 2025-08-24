// Kontextlora.online - Main JavaScript File
// Arabic Gaming Website functionality

(function() {
    'use strict';

    // DOM Elements
    const mobileMenuToggle = document.getElementById('mobileMenuToggle');
    const mainNav = document.querySelector('.main-nav');
    const searchInput = document.getElementById('searchInput');
    const searchBtn = document.getElementById('searchBtn');

    // Initialize app
    document.addEventListener('DOMContentLoaded', function() {
        initMobileMenu();
        initSearch();
        initScrollEffects();
        initGameCards();
        initDropdowns();
    });

    // Mobile Menu Functionality
    function initMobileMenu() {
        if (mobileMenuToggle && mainNav) {
            mobileMenuToggle.addEventListener('click', function() {
                mainNav.classList.toggle('active');
                
                // Update button icon
                if (mainNav.classList.contains('active')) {
                    mobileMenuToggle.innerHTML = '✕';
                } else {
                    mobileMenuToggle.innerHTML = '☰';
                }
            });

            // Close mobile menu when clicking outside
            document.addEventListener('click', function(e) {
                if (!mainNav.contains(e.target) && !mobileMenuToggle.contains(e.target)) {
                    mainNav.classList.remove('active');
                    mobileMenuToggle.innerHTML = '☰';
                }
            });

            // Close mobile menu when window is resized to desktop
            window.addEventListener('resize', function() {
                if (window.innerWidth > 768) {
                    mainNav.classList.remove('active');
                    mobileMenuToggle.innerHTML = '☰';
                }
            });
        }
    }

    // Search Functionality
    function initSearch() {
        if (searchInput && searchBtn) {
            // Handle search button click
            searchBtn.addEventListener('click', performSearch);
            
            // Handle Enter key in search input
            searchInput.addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    performSearch();
                }
            });

            // Live search suggestions (simplified version)
            searchInput.addEventListener('input', function() {
                const query = this.value.toLowerCase().trim();
                if (query.length > 2) {
                    // In a real implementation, you'd fetch suggestions from an API
                    // For now, we'll just highlight matching game cards
                    highlightMatchingGames(query);
                } else {
                    clearHighlights();
                }
            });
        }
    }

    function performSearch() {
        const query = searchInput.value.toLowerCase().trim();
        if (query) {
            // In a real implementation, redirect to search results page
            // For demo, we'll scroll to games section and filter
            const gamesSection = document.getElementById('featured-games');
            if (gamesSection) {
                gamesSection.scrollIntoView({ behavior: 'smooth' });
                filterGames(query);
            }
        }
    }

    function highlightMatchingGames(query) {
        const gameCards = document.querySelectorAll('.game-card');
        gameCards.forEach(card => {
            const title = card.querySelector('h3')?.textContent.toLowerCase() || '';
            const description = card.querySelector('p')?.textContent.toLowerCase() || '';
            
            if (title.includes(query) || description.includes(query)) {
                card.style.outline = '2px solid var(--primary-color)';
                card.style.transform = 'scale(1.02)';
            } else {
                card.style.outline = 'none';
                card.style.transform = 'none';
            }
        });
    }

    function clearHighlights() {
        const gameCards = document.querySelectorAll('.game-card');
        gameCards.forEach(card => {
            card.style.outline = 'none';
            card.style.transform = 'none';
        });
    }

    function filterGames(query) {
        const gameCards = document.querySelectorAll('.game-card');
        let visibleCount = 0;

        gameCards.forEach(card => {
            const title = card.querySelector('h3')?.textContent.toLowerCase() || '';
            const description = card.querySelector('p')?.textContent.toLowerCase() || '';
            
            if (title.includes(query) || description.includes(query)) {
                card.style.display = 'block';
                card.style.animation = 'fadeIn 0.5s ease-in-out';
                visibleCount++;
            } else {
                card.style.display = 'none';
            }
        });

        // Show search results message
        showSearchMessage(query, visibleCount);
    }

    function showSearchMessage(query, count) {
        // Remove existing search message
        const existingMessage = document.querySelector('.search-message');
        if (existingMessage) {
            existingMessage.remove();
        }

        // Create new search message
        const message = document.createElement('div');
        message.className = 'search-message';
        message.style.textAlign = 'center';
        message.style.padding = '1rem';
        message.style.margin = '1rem 0';
        message.style.background = 'var(--primary-lighter)';
        message.style.borderRadius = 'var(--radius)';
        message.style.color = 'var(--primary-color)';
        
        if (count > 0) {
            message.innerHTML = `تم العثور على ${count} لعبة تحتوي على "${query}"`;
        } else {
            message.innerHTML = `لم يتم العثور على ألعاب تحتوي على "${query}". جرب كلمات أخرى.`;
        }

        // Insert message before games grid
        const gamesGrid = document.querySelector('.games-grid');
        if (gamesGrid) {
            gamesGrid.parentNode.insertBefore(message, gamesGrid);
        }
    }

    // Scroll Effects
    function initScrollEffects() {
        // Smooth reveal animations
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver(function(entries) {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                }
            });
        }, observerOptions);

        // Observe elements for animation
        const animatedElements = document.querySelectorAll('.game-card, .category-card, .blog-card');
        animatedElements.forEach(el => observer.observe(el));

        // Add CSS for animations
        const style = document.createElement('style');
        style.textContent = `
            .game-card, .category-card, .blog-card {
                opacity: 0;
                transform: translateY(20px);
                transition: opacity 0.6s ease, transform 0.6s ease;
            }
            
            .animate-in {
                opacity: 1 !important;
                transform: translateY(0) !important;
            }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: scale(0.95); }
                to { opacity: 1; transform: scale(1); }
            }
        `;
        document.head.appendChild(style);

        // Parallax effect for hero section
        window.addEventListener('scroll', function() {
            const scrolled = window.pageYOffset;
            const hero = document.querySelector('.hero');
            if (hero) {
                const rate = scrolled * -0.5;
                hero.style.transform = `translateY(${rate}px)`;
            }
        });
    }

    // Game Cards Enhancements
    function initGameCards() {
        const gameCards = document.querySelectorAll('.game-card');
        
        gameCards.forEach(card => {
            // Add loading state for game images
            const img = card.querySelector('.game-image img');
            if (img) {
                img.addEventListener('load', function() {
                    this.style.opacity = '1';
                });
                
                img.addEventListener('error', function() {
                    this.src = 'images/placeholder-game.jpg'; // Fallback image
                    this.alt = 'صورة اللعبة غير متوفرة';
                });
                
                // Set initial opacity to 0 for fade-in effect
                img.style.opacity = '0';
                img.style.transition = 'opacity 0.3s ease';
            }

            // Add click tracking (for analytics)
            const playButton = card.querySelector('.play-button');
            if (playButton) {
                playButton.addEventListener('click', function(e) {
                    const gameTitle = card.querySelector('h3')?.textContent || 'Unknown Game';
                    
                    // Track game click (you can integrate with Google Analytics here)
                    if (typeof gtag !== 'undefined') {
                        gtag('event', 'game_click', {
                            'game_title': gameTitle,
                            'event_category': 'Games',
                            'event_label': gameTitle
                        });
                    }
                    
                    // Add click effect
                    this.style.transform = 'scale(0.95)';
                    setTimeout(() => {
                        this.style.transform = 'scale(1.05)';
                    }, 150);
                });
            }
        });
    }

    // Dropdown Menus
    function initDropdowns() {
        const dropdownToggles = document.querySelectorAll('.dropdown-toggle');
        
        dropdownToggles.forEach(toggle => {
            toggle.addEventListener('click', function(e) {
                e.preventDefault();
                const dropdown = this.parentNode;
                const menu = dropdown.querySelector('.dropdown-menu');
                
                // Close other open dropdowns
                document.querySelectorAll('.dropdown').forEach(other => {
                    if (other !== dropdown) {
                        other.classList.remove('active');
                    }
                });
                
                // Toggle current dropdown
                dropdown.classList.toggle('active');
            });
        });

        // Close dropdowns when clicking outside
        document.addEventListener('click', function(e) {
            if (!e.target.closest('.dropdown')) {
                document.querySelectorAll('.dropdown').forEach(dropdown => {
                    dropdown.classList.remove('active');
                });
            }
        });

        // Add CSS for active state
        const style = document.createElement('style');
        style.textContent = `
            .dropdown.active .dropdown-menu {
                opacity: 1;
                visibility: visible;
                transform: translateY(0);
            }
        `;
        document.head.appendChild(style);
    }

    // Utility Functions
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // Performance optimization - lazy load images
    function initLazyLoading() {
        if ('IntersectionObserver' in window) {
            const imageObserver = new IntersectionObserver((entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const img = entry.target;
                        img.src = img.dataset.src;
                        img.classList.remove('lazy');
                        imageObserver.unobserve(img);
                    }
                });
            });

            document.querySelectorAll('img[data-src]').forEach(img => {
                imageObserver.observe(img);
            });
        }
    }

    // Initialize lazy loading
    initLazyLoading();

    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Page loading animation
    window.addEventListener('load', function() {
        document.body.classList.add('loaded');
        
        // Add CSS for loading state
        const style = document.createElement('style');
        style.textContent = `
            body:not(.loaded) {
                overflow: hidden;
            }
            
            body:not(.loaded)::before {
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: var(--background);
                z-index: 9999;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            
            body:not(.loaded)::after {
                content: '🎮';
                position: fixed;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                font-size: 3rem;
                z-index: 10000;
                animation: bounce 1s infinite;
            }
            
            @keyframes bounce {
                0%, 20%, 50%, 80%, 100% { transform: translate(-50%, -50%) translateY(0); }
                40% { transform: translate(-50%, -50%) translateY(-20px); }
                60% { transform: translate(-50%, -50%) translateY(-10px); }
            }
        `;
        document.head.appendChild(style);
    });

    // Error handling for failed resource loads
    window.addEventListener('error', function(e) {
        if (e.target.tagName === 'IMG') {
            e.target.src = 'images/placeholder-game.jpg';
        }
    }, true);

})();