// Portfolio Interactivity

document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for navigation links
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            if (href.startsWith('#')) {
                e.preventDefault();
                const targetId = href.substring(1);
                const targetElement = document.getElementById(targetId);
                
                if (targetElement) {
                    targetElement.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });

    // Contact form submission
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;
            const message = document.getElementById('message').value;
            const formMessage = document.getElementById('formMessage');
            
            try {
                const response = await fetch('/api/contact', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ name, email, message })
                });
                
                const result = await response.json();
                
                if (result.success) {
                    formMessage.textContent = 'Message sent successfully!';
                    formMessage.classList.remove('error');
                    contactForm.reset();
                    setTimeout(() => {
                        formMessage.textContent = '';
                    }, 3000);
                } else {
                    formMessage.textContent = 'Error: ' + result.message;
                    formMessage.classList.add('error');
                }
            } catch (error) {
                formMessage.textContent = 'Error sending message';
                formMessage.classList.add('error');
            }
        });
    }

    // Intersection Observer for fade-in animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe gallery items and service cards
    const galleryItems = document.querySelectorAll('.gallery-item, .service-card, .stat-box, .skill-item');
    galleryItems.forEach(item => {
        item.style.opacity = '0';
        item.style.transform = 'translateY(20px)';
        item.style.transition = 'all 0.6s ease';
        observer.observe(item);
    });

    // Parallax effect on hero section
    const hero = document.querySelector('.hero');
    if (hero) {
        window.addEventListener('scroll', function() {
            const scrollPosition = window.pageYOffset;
            hero.style.backgroundPosition = `0 ${scrollPosition * 0.5}px`;
        });
    }

    // Animate skill bars on scroll
    const skillItems = document.querySelectorAll('.skill-item');
    const skillObserver = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const skillFill = entry.target.querySelector('.skill-fill');
                if (skillFill && !skillFill.style.width) {
                    const level = entry.target.querySelector('.skill-level').textContent;
                    skillFill.style.width = level;
                }
                skillObserver.unobserve(entry.target);
            }
        });
    }, observerOptions);

    skillItems.forEach(item => {
        skillObserver.observe(item);
    });

    // Initialize FAQ accordion
    const faqQuestions = document.querySelectorAll('.faq-question');
    faqQuestions.forEach(question => {
        question.addEventListener('click', function() {
            const item = this.parentElement;
            item.classList.toggle('active');
            const answer = item.querySelector('.faq-answer');
            const icon = this.querySelector('.faq-icon');
            
            if (item.classList.contains('active')) {
                answer.style.maxHeight = answer.scrollHeight + 'px';
                icon.textContent = '−';
            } else {
                answer.style.maxHeight = '0';
                icon.textContent = '+';
            }
        });
    });
});

// Utility: Fetch and display data from APIs
async function loadAPIData(endpoint) {
    try {
        const response = await fetch(`/api${endpoint}`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    } catch (error) {
        console.error(`Error fetching ${endpoint}:`, error);
        return null;
    }
}

// Analytics tracking
class PortfolioAnalytics {
    constructor() {
        this.events = [];
    }

    trackEvent(category, action, label) {
        const event = {
            category,
            action,
            label,
            timestamp: new Date().toISOString()
        };
        this.events.push(event);
        localStorage.setItem('portfolio_events', JSON.stringify(this.events));
    }

    trackPageView(page) {
        this.trackEvent('Page', 'View', page);
    }

    trackFormSubmit(formName) {
        this.trackEvent('Form', 'Submit', formName);
    }

    trackCTAClick(buttonName) {
        this.trackEvent('CTA', 'Click', buttonName);
    }

    getAnalytics() {
        return this.events;
    }
}

const analytics = new PortfolioAnalytics();
analytics.trackPageView(window.location.pathname);

// Track CTA button clicks
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('cta-btn') || e.target.classList.contains('plan-btn')) {
        analytics.trackCTAClick(e.target.textContent.trim());
    }
});

// Dark mode toggle functionality
function initDarkModeToggle() {
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    if (isDarkMode) {
        document.body.classList.add('dark-mode');
    }
}

function toggleDarkMode() {
    const isDarkMode = document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', isDarkMode);
}

// Parallax scrolling effect
window.addEventListener('scroll', function() {
    const parallaxElements = document.querySelectorAll('[data-parallax]');
    parallaxElements.forEach(element => {
        const speed = element.getAttribute('data-parallax');
        element.style.transform = `translateY(${window.scrollY * speed}px)`;
    });
});

// Console ASCII art
console.log(`
  ╔═══════════════════════════════════╗
  ║                                   ║
  ║   🟢 m6r.site - Portfolio 🟢    ║
  ║                                   ║
  ║  Softwares Production             ║
  ║  Green Cyberpunk Aesthetic        ║
  ║                                   ║
  ╚═══════════════════════════════════╝
`);

