// Main JavaScript file for E-Paper Website

$(document).ready(function() {
    // Initialize the website
    initializeWebsite();
    
    // Set current date
    setCurrentDate();
    
    // Initialize smooth scrolling
    initSmoothScrolling();
    
    // Initialize tooltips and popovers
    initBootstrapComponents();
    
    // Initialize search functionality
    initSearchFeatures();
    
    // Initialize newsletter subscription
    initNewsletterSubscription();
    
    // Initialize page navigation
    initPageNavigation();
    
    // Initialize advertisement tracking
    initAdvertisementTracking();
    
    // Initialize lazy loading
    initLazyLoading();
    
    // Initialize responsive features
    initResponsiveFeatures();
});

// Website initialization
function initializeWebsite() {
    console.log('E-Paper Website Initialized');
    
    // Add loading animation to buttons
    $('.btn').on('click', function() {
        var $btn = $(this);
        if (!$btn.hasClass('no-loading')) {
            $btn.append(' <span class="loading-spinner"></span>');
        }
    });
    
    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);
    
    // Add fade-in animation to cards
    $('.card').addClass('fade-in');
    
    // Initialize intersection observer for animations
    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('slide-up');
                }
            });
        });
        
        document.querySelectorAll('.card, .stat-item').forEach(el => {
            observer.observe(el);
        });
    }
}

// Set current date in header
function setCurrentDate() {
    const now = new Date();
    const options = { 
        weekday: 'long', 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
    };
    const currentDate = now.toLocaleDateString('en-US', options);
    $('#current-date').text(currentDate);
}

// Initialize smooth scrolling
function initSmoothScrolling() {
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        
        var target = this.hash;
        var $target = $(target);
        
        if ($target.length) {
            $('html, body').animate({
                scrollTop: $target.offset().top - 100
            }, 1000, 'easeInOutExpo');
        }
    });
}

// Initialize Bootstrap components
function initBootstrapComponents() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

// Search functionality
function initSearchFeatures() {
    const searchForm = $('.search-form');
    const searchInput = searchForm.find('input[name="q"]');
    
    // Add search suggestions (if needed)
    searchInput.on('input', function() {
        const query = $(this).val();
        if (query.length > 2) {
            // Implement search suggestions here
            // This could be an AJAX call to get suggestions
        }
    });
    
    // Search form validation
    searchForm.on('submit', function(e) {
        const query = searchInput.val().trim();
        if (query.length < 2) {
            e.preventDefault();
            showAlert('Please enter at least 2 characters to search.', 'warning');
            searchInput.focus();
        }
    });
    
    // Highlight search terms in results
    if (window.location.pathname === '/search/') {
        const urlParams = new URLSearchParams(window.location.search);
        const searchTerm = urlParams.get('q');
        if (searchTerm) {
            highlightSearchTerms(searchTerm);
        }
    }
}

// Newsletter subscription
function initNewsletterSubscription() {
    $('form[action*="subscribe"]').on('submit', function(e) {
        const email = $(this).find('input[name="email"]').val();
        
        if (!isValidEmail(email)) {
            e.preventDefault();
            showAlert('Please enter a valid email address.', 'warning');
            return false;
        }
        
        // Add loading state
        const submitBtn = $(this).find('button[type="submit"]');
        submitBtn.prop('disabled', true).html('<i class="fas fa-spinner fa-spin"></i>');
    });
}

// Page navigation for e-paper viewing
function initPageNavigation() {
    // Keyboard navigation
    $(document).on('keydown', function(e) {
        if ($('.page-detail').length > 0) {
            if (e.keyCode === 37) { // Left arrow
                const prevLink = $('.pagination .page-item.previous a');
                if (prevLink.length) {
                    window.location.href = prevLink.attr('href');
                }
            } else if (e.keyCode === 39) { // Right arrow
                const nextLink = $('.pagination .page-item.next a');
                if (nextLink.length) {
                    window.location.href = nextLink.attr('href');
                }
            }
        }
    });
    
    // Touch gestures for mobile
    if ('ontouchstart' in window) {
        let startX, startY, endX, endY;
        
        $('.page-image').on('touchstart', function(e) {
            startX = e.originalEvent.touches[0].clientX;
            startY = e.originalEvent.touches[0].clientY;
        });
        
        $('.page-image').on('touchend', function(e) {
            endX = e.originalEvent.changedTouches[0].clientX;
            endY = e.originalEvent.changedTouches[0].clientY;
            
            const deltaX = endX - startX;
            const deltaY = Math.abs(endY - startY);
            
            // Swipe left (next page)
            if (deltaX < -50 && deltaY < 100) {
                const nextLink = $('.pagination .page-item.next a');
                if (nextLink.length) {
                    window.location.href = nextLink.attr('href');
                }
            }
            // Swipe right (previous page)
            else if (deltaX > 50 && deltaY < 100) {
                const prevLink = $('.pagination .page-item.previous a');
                if (prevLink.length) {
                    window.location.href = prevLink.attr('href');
                }
            }
        });
    }
    
    // Page thumbnail navigation
    $('.page-thumbnail').on('click', function() {
        const pageUrl = $(this).data('page-url');
        if (pageUrl) {
            window.location.href = pageUrl;
        }
    });
    
    // Full-screen image viewing
    $('.page-image').on('click', function() {
        const imgSrc = $(this).attr('src');
        openImageModal(imgSrc);
    });
}

// Advertisement tracking
function initAdvertisementTracking() {
    $('.advertisement a, .advertisement img').on('click', function() {
        const adId = $(this).closest('.advertisement').data('ad-id');
        if (adId) {
            // Track advertisement click
            $.post('/ad-click/' + adId + '/', {
                csrfmiddlewaretoken: $('[name=csrfmiddlewaretoken]').val()
            });
        }
    });
}

// Lazy loading for images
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
    } else {
        // Fallback for browsers without IntersectionObserver
        $('img[data-src]').each(function() {
            $(this).attr('src', $(this).data('src'));
        });
    }
}

// Responsive features
function initResponsiveFeatures() {
    // Mobile menu enhancements
    $('.navbar-toggler').on('click', function() {
        $(this).toggleClass('active');
    });
    
    // Close mobile menu when clicking outside
    $(document).on('click', function(e) {
        if (!$(e.target).closest('.navbar').length) {
            $('.navbar-collapse').removeClass('show');
            $('.navbar-toggler').removeClass('active');
        }
    });
    
    // Responsive table handling
    $('.table-responsive').each(function() {
        if ($(this).find('table').width() > $(this).width()) {
            $(this).addClass('table-scroll');
        }
    });
    
    // Handle window resize
    $(window).on('resize', function() {
        // Adjust card heights
        adjustCardHeights();
        
        // Handle navigation on small screens
        if ($(window).width() < 768) {
            $('.navbar-nav .dropdown').removeClass('show');
        }
    });
}

// Utility functions
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function showAlert(message, type = 'info') {
    const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    // Remove existing alerts
    $('.alert').remove();
    
    // Add new alert at the top of the page
    $('main.main-content').prepend(`<div class="container mt-3">${alertHtml}</div>`);
    
    // Auto-hide after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);
}

function highlightSearchTerms(searchTerm) {
    const regex = new RegExp(`(${searchTerm})`, 'gi');
    $('.search-result-item').each(function() {
        const $this = $(this);
        const text = $this.html();
        const highlightedText = text.replace(regex, '<mark>$1</mark>');
        $this.html(highlightedText);
    });
}

function openImageModal(imageSrc) {
    const modalHtml = `
        <div class="modal fade" id="imageModal" tabindex="-1">
            <div class="modal-dialog modal-lg modal-dialog-centered">
                <div class="modal-content">
                    <div class="modal-header">
                        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body text-center">
                        <img src="${imageSrc}" class="img-fluid" alt="E-Paper Page">
                    </div>
                </div>
            </div>
        </div>
    `;
    
    // Remove existing modal
    $('#imageModal').remove();
    
    // Add new modal
    $('body').append(modalHtml);
    
    // Show modal
    const modal = new bootstrap.Modal(document.getElementById('imageModal'));
    modal.show();
}

function adjustCardHeights() {
    // Make cards in the same row have equal heights
    $('.row .card').each(function() {
        $(this).height('auto');
    });
    
    $('.row').each(function() {
        let maxHeight = 0;
        $(this).find('.card').each(function() {
            const cardHeight = $(this).outerHeight();
            if (cardHeight > maxHeight) {
                maxHeight = cardHeight;
            }
        });
        
        if (maxHeight > 0) {
            $(this).find('.card').height(maxHeight);
        }
    });
}

// PDF viewer functionality
function initPDFViewer() {
    $('.pdf-viewer').each(function() {
        const pdfUrl = $(this).data('pdf-url');
        if (pdfUrl) {
            // Initialize PDF.js viewer
            // This would require PDF.js library to be included
        }
    });
}

// Print functionality
function printPage() {
    window.print();
}

// Share functionality
function shareEPaper(title, url) {
    if (navigator.share) {
        navigator.share({
            title: title,
            url: url
        });
    } else {
        // Fallback - copy to clipboard
        navigator.clipboard.writeText(url).then(function() {
            showAlert('Link copied to clipboard!', 'success');
        });
    }
}

// Download progress tracking
function trackDownload(downloadUrl, filename) {
    // Track download analytics
    if (typeof gtag !== 'undefined') {
        gtag('event', 'download', {
            event_category: 'E-Paper',
            event_label: filename,
            value: 1
        });
    }
    
    // Start download
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Performance monitoring
function initPerformanceMonitoring() {
    // Monitor page load time
    window.addEventListener('load', function() {
        const loadTime = performance.now();
        console.log('Page load time:', loadTime + 'ms');
        
        // Send to analytics if needed
        if (typeof gtag !== 'undefined') {
            gtag('event', 'timing_complete', {
                name: 'load',
                value: Math.round(loadTime)
            });
        }
    });
}

// Initialize performance monitoring
initPerformanceMonitoring();

// Service Worker registration for PWA (if needed)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/sw.js')
            .then(function(registration) {
                console.log('ServiceWorker registration successful');
            })
            .catch(function(err) {
                console.log('ServiceWorker registration failed');
            });
    });
}

// Error handling
window.addEventListener('error', function(e) {
    console.error('JavaScript error:', e.error);
    // You could send this to an error tracking service
});

// Accessibility improvements
function initAccessibility() {
    // Add skip to content link
    const skipLink = '<a href="#main-content" class="sr-only sr-only-focusable">Skip to main content</a>';
    $('body').prepend(skipLink);
    
    // Improve focus management
    $('.modal').on('shown.bs.modal', function() {
        $(this).find('[autofocus]').focus();
    });
    
    // Add ARIA labels where needed
    $('button[data-bs-toggle="collapse"]').attr('aria-expanded', 'false');
    
    // Keyboard navigation improvements
    $('.dropdown-toggle').on('keydown', function(e) {
        if (e.keyCode === 13 || e.keyCode === 32) { // Enter or Space
            e.preventDefault();
            $(this).dropdown('toggle');
        }
    });
}

// Initialize accessibility features
initAccessibility();
