// Portfolio Website JavaScript Functionality with Backend Integration

// ============================================
// BACKEND API CONFIGURATION
// ============================================
const API_BASE_URL = 'http://localhost:8000/api';

// ============================================
// 1. SMOOTH SCROLLING FOR NAVIGATION LINKS
// ============================================
document.querySelectorAll('nav a, .btn, .footer-section a').forEach(link => {
    link.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        
        // Only handle internal section links
        if (href.startsWith('#') && href !== '#') {
            e.preventDefault();
            const targetId = href.substring(1);
            const targetSection = document.getElementById(targetId);
            
            if (targetSection) {
                targetSection.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
                
                // Update active nav link
                updateActiveNav(href);
                
                // Close mobile menu if open
                closeMobileMenu();
            }
        }
    });
});

// ============================================
// 2. ACTIVE NAVIGATION HIGHLIGHTING
// ============================================
function updateActiveNav(activeHref) {
    document.querySelectorAll('nav a').forEach(link => {
        link.classList.remove('active');
    });
    
    if (activeHref) {
        const activeLink = document.querySelector(`nav a[href="${activeHref}"]`);
        if (activeLink) {
            activeLink.classList.add('active');
        }
    }
}

// Update active nav on scroll
window.addEventListener('scroll', () => {
    const sections = document.querySelectorAll('section');
    let currentSection = '';
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        
        if (window.pageYOffset >= sectionTop - 200) {
            currentSection = section.getAttribute('id');
        }
    });
    
    if (currentSection) {
        updateActiveNav(`#${currentSection}`);
    }
});

// ============================================
// 3. MOBILE MENU TOGGLE
// ============================================
function setupMobileMenu() {
    const header = document.querySelector('header');
    const nav = document.querySelector('nav');
    
    if (window.innerWidth <= 768) {
        if (!document.querySelector('.menu-toggle')) {
            const menuToggle = document.createElement('button');
            menuToggle.className = 'menu-toggle';
            menuToggle.innerHTML = '<i class="fas fa-bars"></i>';
            menuToggle.setAttribute('aria-label', 'Toggle Menu');
            
            header.querySelector('.container').appendChild(menuToggle);
            
            menuToggle.addEventListener('click', () => {
                nav.classList.toggle('active');
                menuToggle.querySelector('i').classList.toggle('fa-bars');
                menuToggle.querySelector('i').classList.toggle('fa-times');
            });
        }
    }
}

function closeMobileMenu() {
    const nav = document.querySelector('nav');
    const menuToggle = document.querySelector('.menu-toggle');
    
    if (nav && menuToggle) {
        nav.classList.remove('active');
        menuToggle.querySelector('i').classList.add('fa-bars');
        menuToggle.querySelector('i').classList.remove('fa-times');
    }
}

// ============================================
// 4. FORM VALIDATION & SUBMISSION WITH BACKEND
// ============================================
const contactForm = document.querySelector('.contact-form');

if (contactForm) {
    contactForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const name = this.querySelector('input[name="name"]');
        const email = this.querySelector('input[name="email"]');
        const message = this.querySelector('textarea[name="message"]');
        const submitBtn = this.querySelector('button[type="submit"]');
        
        // Validate fields
        if (!validateForm(name, email, message)) {
            showNotification('Please fill all fields correctly', 'error');
            return;
        }
        
        // Prepare data
        const formData = {
            name: name.value.trim(),
            email: email.value.trim(),
            subject: 'Portfolio Contact Form',
            message: message.value.trim()
        };
        
        // Show loading state
        const originalText = submitBtn.textContent;
        submitBtn.textContent = 'Sending...';
        submitBtn.disabled = true;
        
        try {
            // Send to backend
            const response = await fetch(`${API_BASE_URL}/contact/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });
            
            const result = await response.json();
            
            if (response.ok && result.success) {
                showNotification('Message sent successfully! I\'ll get back to you soon.', 'success');
                contactForm.reset();
                document.querySelectorAll('.contact-form input, .contact-form textarea').forEach(field => {
                    field.style.borderColor = '';
                    field.style.boxShadow = '';
                });
            } else {
                showNotification(result.message || 'Error sending message. Please try again.', 'error');
            }
        } catch (error) {
            console.error('Error: - functions.js:164', error);
            showNotification('Error sending message. Please try again.', 'error');
        } finally {
            submitBtn.textContent = originalText;
            submitBtn.disabled = false;
        }
    });
}

function validateForm(nameInput, emailInput, messageInput) {
    // Validate name
    if (nameInput.value.trim().length < 2) {
        highlightField(nameInput, false);
        return false;
    }
    highlightField(nameInput, true);
    
    // Validate email
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(emailInput.value)) {
        highlightField(emailInput, false);
        return false;
    }
    highlightField(emailInput, true);
    
    // Validate message
    if (messageInput.value.trim().length < 10) {
        highlightField(messageInput, false);
        return false;
    }
    highlightField(messageInput, true);
    
    return true;
}

function highlightField(field, isValid) {
    if (isValid) {
        field.style.borderColor = '#00ff22';
        field.style.boxShadow = '0 0 10px rgba(0, 255, 34, 0.3)';
    } else {
        field.style.borderColor = '#ff4444';
        field.style.boxShadow = '0 0 10px rgba(255, 68, 68, 0.3)';
    }
}

// ============================================
// 5. NOTIFICATION SYSTEM
// ============================================
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        font-weight: 500;
        z-index: 1000;
        animation: slideIn 0.4s ease;
        font-size: 0.95rem;
        letter-spacing: 0.3px;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
    `;
    
    if (type === 'success') {
        notification.style.background = 'linear-gradient(135deg, #00ff22 0%, #10a702 100%)';
        notification.style.color = '#000';
    } else if (type === 'error') {
        notification.style.background = 'linear-gradient(135deg, #ff4444 0%, #cc0000 100%)';
        notification.style.color = '#fff';
    } else {
        notification.style.background = 'linear-gradient(135deg, #00d4ff 0%, #0099cc 100%)';
        notification.style.color = '#fff';
    }
    
    document.body.appendChild(notification);
    
    // Remove after 4 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.4s ease';
        setTimeout(() => notification.remove(), 400);
    }, 4000);
}

// ============================================
// 6. SCROLL ANIMATIONS (FADE IN ON SCROLL)
// ============================================
function observeElements() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'fadeInUp 0.8s ease forwards';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe all skill cards, project cards, and stat cards
    document.querySelectorAll('.skill-card, .project-card, .stat').forEach(element => {
        element.style.opacity = '0';
        observer.observe(element);
    });
}

// ============================================
// 7. KEYBOARD NAVIGATION ACCESSIBILITY
// ============================================
document.addEventListener('keydown', (e) => {
    // Skip to main content with '/' key
    if (e.key === '/') {
        e.preventDefault();
        document.querySelector('#home').focus();
    }
    
    // Close mobile menu with 'Escape'
    if (e.key === 'Escape') {
        closeMobileMenu();
    }
});

// ============================================
// 8. PARALLAX EFFECT FOR HOME SECTION
// ============================================
const homeSection = document.getElementById('home');
if (homeSection) {
    window.addEventListener('scroll', () => {
        const scrollPosition = window.pageYOffset;
        const homeVideo = homeSection.querySelector('.home-video');
        const homeText = homeSection.querySelector('.home-text');
        
        if (homeVideo) {
            homeVideo.style.transform = `translateY(${scrollPosition * 0.5}px)`;
        }
        
        if (homeText) {
            homeText.style.opacity = Math.max(0, 1 - scrollPosition / 500);
        }
    });
}

// ============================================
// 9. PROJECT CARD INTERACTIONS & BACKEND
// ============================================
document.querySelectorAll('.project-card').forEach((card, index) => {
    card.addEventListener('click', function(e) {
        if (!e.target.closest('a')) {
            showNotification(`Project ${index + 1} - Coming Soon! Click "View Project" to learn more.`, 'info');
        }
    });
    
    // View tracking (optional - track when user hovers)
    card.addEventListener('mouseenter', async () => {
        // You can add backend call to increment project views
    });
});

// ============================================
// 10. VISITOR ANALYTICS TRACKING
// ============================================
async function trackVisitor() {
    try {
        const analyticsData = {
            ip_address: '0.0.0.0', // Backend will get real IP
            user_agent: navigator.userAgent,
            page_url: window.location.href,
            page_title: document.title,
            session_duration: 0,
            scroll_depth: 0,
            device_type: /Mobile|Android|iPhone/.test(navigator.userAgent) ? 'mobile' : 'desktop'
        };
        
        await fetch(`${API_BASE_URL}/visitor/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(analyticsData)
        });
    } catch (error) {
        console.error('Analytics tracking error: - functions.js:350', error);
    }
}

// ============================================
// 11. SCROLL TO TOP BUTTON
// ============================================


// ============================================
// 12. SEARCH FUNCTIONALITY
// ============================================
function setupSearch() {
    const searchInput = document.querySelector('.search-input');
    const searchBtn = document.querySelector('.search-btn');
    
    if (!searchInput || !searchBtn) return;
    
    const projectCards = document.querySelectorAll('.project-card');
    
    function filterProjects() {
        const searchTerm = searchInput.value.toLowerCase();
        
        if (searchTerm === '') {
            // Show all projects if search is empty
            projectCards.forEach(card => {
                card.style.display = '';
                card.style.animation = 'fadeInUp 0.5s ease forwards';
            });
            return;
        }
        
        projectCards.forEach(card => {
            const title = card.querySelector('h3')?.textContent.toLowerCase() || '';
            const description = card.querySelector('p')?.textContent.toLowerCase() || '';
            
            if (title.includes(searchTerm) || description.includes(searchTerm)) {
                card.style.display = '';
                card.style.animation = 'fadeInUp 0.5s ease forwards';
            } else {
                card.style.display = 'none';
            }
        });
    }
    
    // Search on input
    searchInput.addEventListener('input', filterProjects);
    
    // Search on button click
    searchBtn.addEventListener('click', () => {
        filterProjects();
        
        // Scroll to projects section
        const projectsSection = document.getElementById('projects');
        if (projectsSection) {
            projectsSection.scrollIntoView({ behavior: 'smooth' });
        }
    });
    
    // Search on Enter key
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            filterProjects();
            const projectsSection = document.getElementById('projects');
            if (projectsSection) {
                projectsSection.scrollIntoView({ behavior: 'smooth' });
            }
        }
    });
}

// ============================================
// 13. OPTIONS MENU FUNCTIONALITY
// ============================================
function setupOptionsMenu() {
    const optionsBtn = document.querySelector('.options-btn');
    const optionsDropdown = document.querySelector('.options-dropdown');
    const optionItems = document.querySelectorAll('.option-item');
    
    if (!optionsBtn || !optionsDropdown) return;
    
    // Toggle menu on button click
    optionsBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        optionsDropdown.classList.toggle('active');
    });
    
    // Handle option item clicks
    optionItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const text = item.querySelector('span').textContent;
            
            // Close menu after selection
            optionsDropdown.classList.remove('active');
            
            // Handle different options
            if (text === 'Download Resume') {
                showNotification('Resume download feature coming soon!', 'info');
                // TODO: Add actual resume download link
            } else if (text === 'Dark Mode') {
                toggleDarkMode();
            } else if (text === 'Contact Me') {
                document.getElementById('contact').scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
    
    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.options-menu')) {
            optionsDropdown.classList.remove('active');
        }
    });
    
    // Close menu on Escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            optionsDropdown.classList.remove('active');
        }
    });
}

// Dark mode toggle function (optional feature)
function toggleDarkMode() {
    const html = document.documentElement;
    const isDarkMode = html.getAttribute('data-theme') === 'dark';
    
    if (isDarkMode) {
        html.removeAttribute('data-theme');
        localStorage.setItem('theme', 'light');
        showNotification('Light mode enabled', 'info');
    } else {
        html.setAttribute('data-theme', 'dark');
        localStorage.setItem('theme', 'dark');
        showNotification('Dark mode enabled', 'info');
    }
}

// Load saved theme preference
function loadThemePreference() {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.documentElement.setAttribute('data-theme', 'dark');
    }
}
// ============================================
// 15. INITIALIZATION
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    // Initialize all features
    loadThemePreference();
    setupMobileMenu();
    observeElements();
    createScrollToTopButton();
    setupSearch();
    setupOptionsMenu();
    trackVisitor();
    
    // Add fade-in animation to initial elements
    document.querySelectorAll('section').forEach((section, index) => {
        section.style.animation = `fadeIn 0.8s ease ${index * 0.1}s forwards`;
    });
    
    // Log initialization
    console.log('Portfolio website initialized successfully! - functions.js:515');
    console.log(`API Base URL: ${API_BASE_URL} - functions.js:516`);
});

// Handle window resize for responsive menu
let resizeTimer;
window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
        setupMobileMenu();
    }, 250);
});
