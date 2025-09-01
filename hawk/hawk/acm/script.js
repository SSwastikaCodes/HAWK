// HaWk Website JavaScript
document.addEventListener('DOMContentLoaded', function() {
    
    // Loading Screen Logic
    const loadingScreen = document.getElementById('loading-screen');
    const mainContent = document.getElementById('main-content');
    
    // Simulate loading process
    setTimeout(() => {
        loadingScreen.style.opacity = '0';
        setTimeout(() => {
            loadingScreen.style.display = 'none';
            mainContent.classList.remove('hidden');
            mainContent.style.opacity = '1';
            
            // Initialize animations and interactions
            initializeWebsite();
        }, 500);
    }, 3000);
    
    // Initialize website functionality
    function initializeWebsite() {
        initializeNavigation();
        initializeScrollAnimations();
        initializeParticleSystem();
        initializeTypingEffect();
        initializeButtonEffects();
        initializeDashboardAnimations();
    }
    
    // Navigation functionality
    function initializeNavigation() {
        const navToggle = document.querySelector('.nav-toggle');
        const navMenu = document.querySelector('.nav-menu');
        const navbar = document.querySelector('.navbar');
        
        // Mobile menu toggle
        if (navToggle) {
            navToggle.addEventListener('click', () => {
                navMenu.classList.toggle('active');
                navToggle.classList.toggle('active');
            });
        }
        
        // Smooth scrolling for navigation links
        const navLinks = document.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = link.getAttribute('href');
                const targetSection = document.querySelector(targetId);
                
                if (targetSection) {
                    const offsetTop = targetSection.offsetTop - 70; // Account for fixed navbar
                    window.scrollTo({
                        top: offsetTop,
                        behavior: 'smooth'
                    });
                }
            });
        });
        
        // Navbar background on scroll
        window.addEventListener('scroll', () => {
            if (window.scrollY > 100) {
                navbar.style.background = 'rgba(10, 10, 10, 0.98)';
                navbar.style.boxShadow = '0 4px 20px rgba(0, 0, 0, 0.3)';
            } else {
                navbar.style.background = 'rgba(10, 10, 10, 0.95)';
                navbar.style.boxShadow = 'none';
            }
        });
    }
    
    // Scroll animations
    function initializeScrollAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('aos-animate');
                }
            });
        }, observerOptions);
        
        // Observe all elements with data-aos attribute
        const animatedElements = document.querySelectorAll('[data-aos]');
        animatedElements.forEach(el => observer.observe(el));
    }
    
    // Particle system for background
    function initializeParticleSystem() {
        const particlesContainer = document.querySelector('.particles');
        if (!particlesContainer) return;
        
        // Create additional particles
        for (let i = 0; i < 15; i++) {
            createParticle(particlesContainer);
        }
        
        function createParticle(container) {
            const particle = document.createElement('div');
            particle.className = 'floating-particle';
            particle.style.cssText = `
                position: absolute;
                width: ${Math.random() * 4 + 2}px;
                height: ${Math.random() * 4 + 2}px;
                background: ${Math.random() > 0.5 ? 'var(--accent-blue)' : 'var(--accent-green)'};
                border-radius: 50%;
                opacity: ${Math.random() * 0.5 + 0.3};
                left: ${Math.random() * 100}%;
                top: ${Math.random() * 100}%;
                animation: floatParticle ${Math.random() * 8 + 6}s ease-in-out infinite;
                animation-delay: ${Math.random() * 5}s;
            `;
            
            container.appendChild(particle);
        }
        
        // Add CSS animation for particles
        const style = document.createElement('style');
        style.textContent = `
            @keyframes floatParticle {
                0%, 100% { 
                    transform: translateY(0px) translateX(0px) scale(1); 
                    opacity: 0.3; 
                }
                25% { 
                    transform: translateY(-20px) translateX(10px) scale(1.2); 
                    opacity: 0.8; 
                }
                50% { 
                    transform: translateY(-40px) translateX(-5px) scale(0.8); 
                    opacity: 0.5; 
                }
                75% { 
                    transform: translateY(-20px) translateX(-15px) scale(1.1); 
                    opacity: 0.7; 
                }
            }
        `;
        document.head.appendChild(style);
    }
    
    // Typing effect for hero description
    function initializeTypingEffect() {
        const typingText = document.querySelector('.typing-text');
        if (!typingText) return;
        
        const text = typingText.textContent;
        typingText.textContent = '';
        typingText.style.borderRight = 'none';
        
        let i = 0;
        const typeWriter = () => {
            if (i < text.length) {
                typingText.textContent += text.charAt(i);
                i++;
                setTimeout(typeWriter, 100);
            } else {
                // Add blinking cursor after typing
                typingText.style.borderRight = '2px solid var(--accent-blue)';
            }
        };
        
        // Start typing after a delay
        setTimeout(typeWriter, 1000);
    }
    
    // Button hover effects
    function initializeButtonEffects() {
        const buttons = document.querySelectorAll('.btn');
        
        buttons.forEach(button => {
            button.addEventListener('mouseenter', function() {
                this.style.transform = 'translateY(-3px) scale(1.02)';
            });
            
            button.addEventListener('mouseleave', function() {
                this.style.transform = 'translateY(0) scale(1)';
            });
            
            // Add click effect
            button.addEventListener('click', function() {
                this.style.transform = 'translateY(0) scale(0.98)';
                setTimeout(() => {
                    this.style.transform = 'translateY(-3px) scale(1.02)';
                }, 100);
            });
        });
    }
    
    // Dashboard animations
    function initializeDashboardAnimations() {
        const dashboardCard = document.querySelector('.dashboard-card');
        if (!dashboardCard) return;
        
        // Animate chart line
        const chartLine = document.querySelector('.chart-line');
        if (chartLine) {
            setTimeout(() => {
                chartLine.style.width = '100%';
                chartLine.style.transition = 'width 2s ease-in-out';
            }, 1000);
        }
        
        // Animate live feed items
        const feedItems = document.querySelectorAll('.feed-item');
        feedItems.forEach((item, index) => {
            item.style.opacity = '0';
            item.style.transform = 'translateX(-20px)';
            
            setTimeout(() => {
                item.style.transition = 'all 0.5s ease';
                item.style.opacity = '1';
                item.style.transform = 'translateX(0)';
            }, 1500 + (index * 200));
        });
        
        // Simulate real-time updates
        simulateLiveUpdates();
    }
    
    // Simulate live dashboard updates
    function simulateLiveUpdates() {
        const feedItems = document.querySelector('.feed-items');
        if (!feedItems) return;
        
        const newEvents = [
            { time: '14:33:28', event: 'Scanning Discord servers', severity: 'low' },
            { time: '14:34:15', event: 'Threat pattern detected', severity: 'medium' },
            { time: '14:35:02', event: 'AI model analyzing new data', severity: 'info' }
        ];
        
        let eventIndex = 0;
        setInterval(() => {
            if (eventIndex < newEvents.length) {
                addNewFeedItem(newEvents[eventIndex]);
                eventIndex++;
            }
        }, 3000);
    }
    
    // Add new feed item with animation
    function addNewFeedItem(eventData) {
        const feedItems = document.querySelector('.feed-items');
        if (!feedItems) return;
        
        const newItem = document.createElement('div');
        newItem.className = 'feed-item';
        newItem.style.opacity = '0';
        newItem.style.transform = 'translateX(-20px)';
        
        newItem.innerHTML = `
            <span class="timestamp">${eventData.time}</span>
            <span class="event">${eventData.event}</span>
            <span class="severity ${eventData.severity}">${eventData.severity.toUpperCase()}</span>
        `;
        
        feedItems.appendChild(newItem);
        
        // Animate in
        setTimeout(() => {
            newItem.style.transition = 'all 0.5s ease';
            newItem.style.opacity = '1';
            newItem.style.transform = 'translateX(0)';
        }, 100);
        
        // Remove old items to keep feed manageable
        if (feedItems.children.length > 5) {
            const firstItem = feedItems.firstElementChild;
            firstItem.style.transition = 'all 0.5s ease';
            firstItem.style.opacity = '0';
            firstItem.style.transform = 'translateX(20px)';
            
            setTimeout(() => {
                if (firstItem.parentNode) {
                    firstItem.parentNode.removeChild(firstItem);
                }
            }, 500);
        }
    }
    
    // Parallax effect for hero section
    function initializeParallax() {
        window.addEventListener('scroll', () => {
            const scrolled = window.pageYOffset;
            const hero = document.querySelector('.hero');
            const cyberBackground = document.querySelector('.cyber-background');
            
            if (hero && cyberBackground) {
                const rate = scrolled * -0.5;
                cyberBackground.style.transform = `translateY(${rate}px)`;
            }
        });
    }
    
    // Initialize parallax
    initializeParallax();
    
    // Add glitch effect to title on hover
    function initializeGlitchEffect() {
        const glitchText = document.querySelector('.glitch-text');
        if (!glitchText) return;
        
        glitchText.addEventListener('mouseenter', () => {
            glitchText.style.animation = 'glitch 0.3s infinite';
        });
        
        glitchText.addEventListener('mouseleave', () => {
            glitchText.style.animation = 'glitch 3s infinite';
        });
    }
    
    // Initialize glitch effect
    initializeGlitchEffect();
    
    // Add cyber scan effect to feature cards
    function initializeCyberScanEffect() {
        const featureCards = document.querySelectorAll('.feature-card');
        
        featureCards.forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.borderColor = 'var(--accent-blue)';
                this.style.boxShadow = '0 20px 40px rgba(0, 212, 255, 0.3)';
                
                // Add scanning line effect
                const scanLine = document.createElement('div');
                scanLine.className = 'scan-line';
                scanLine.style.cssText = `
                    position: absolute;
                    top: 0;
                    left: 0;
                    width: 100%;
                    height: 2px;
                    background: linear-gradient(90deg, transparent, var(--accent-blue), transparent);
                    animation: scanLine 1s ease-in-out;
                `;
                
                this.appendChild(scanLine);
                
                setTimeout(() => {
                    if (scanLine.parentNode) {
                        scanLine.parentNode.removeChild(scanLine);
                    }
                }, 1000);
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.borderColor = 'var(--border-color)';
                this.style.boxShadow = 'none';
            });
        });
        
        // Add CSS for scan line animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes scanLine {
                0% { transform: translateY(0); opacity: 0; }
                50% { transform: translateY(100px); opacity: 1; }
                100% { transform: translateY(200px); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    }
    
    // Initialize cyber scan effect
    initializeCyberScanEffect();
    
    // Add performance monitoring
    function initializePerformanceMonitoring() {
        // Monitor scroll performance
        let ticking = false;
        
        function updateOnScroll() {
            if (!ticking) {
                requestAnimationFrame(() => {
                    // Update any scroll-based animations here
                    ticking = false;
                });
                ticking = true;
            }
        }
        
        window.addEventListener('scroll', updateOnScroll, { passive: true });
    }
    
    // Initialize performance monitoring
    initializePerformanceMonitoring();
    
    // Add keyboard navigation support
    function initializeKeyboardNavigation() {
        document.addEventListener('keydown', (e) => {
            // Escape key to close any open modals/menus
            if (e.key === 'Escape') {
                const navMenu = document.querySelector('.nav-menu');
                if (navMenu && navMenu.classList.contains('active')) {
                    navMenu.classList.remove('active');
                    document.querySelector('.nav-toggle').classList.remove('active');
                }
            }
            
            // Enter key for buttons
            if (e.key === 'Enter' && document.activeElement.classList.contains('btn')) {
                document.activeElement.click();
            }
        });
    }
    
    // Initialize keyboard navigation
    initializeKeyboardNavigation();
    
    // Add smooth reveal animations for sections
    function initializeSectionReveals() {
        const sections = document.querySelectorAll('section');
        
        const sectionObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -100px 0px'
        });
        
        sections.forEach(section => {
            section.style.opacity = '0';
            section.style.transform = 'translateY(30px)';
            section.style.transition = 'all 0.8s ease';
            sectionObserver.observe(section);
        });
    }
    
    // Initialize section reveals
    initializeSectionReveals();
    
    // Add cyber sound effects (optional)
    function initializeSoundEffects() {
        const buttons = document.querySelectorAll('.btn');
        
        buttons.forEach(button => {
            button.addEventListener('click', () => {
                // Create a subtle click sound effect using Web Audio API
                try {
                    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
                    const oscillator = audioContext.createOscillator();
                    const gainNode = audioContext.createGain();
                    
                    oscillator.connect(gainNode);
                    gainNode.connect(audioContext.destination);
                    
                    oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
                    oscillator.frequency.exponentialRampToValueAtTime(400, audioContext.currentTime + 0.1);
                    
                    gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
                    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
                    
                    oscillator.start(audioContext.currentTime);
                    oscillator.stop(audioContext.currentTime + 0.1);
                } catch (e) {
                    // Web Audio API not supported or blocked
                    console.log('Audio effects not available');
                }
            });
        });
    }
    
    // Initialize sound effects
    initializeSoundEffects();
    
    // Add loading progress indicator
    function updateLoadingProgress() {
        const progressBar = document.querySelector('.loading-progress');
        if (!progressBar) return;
        
        let progress = 0;
        const interval = setInterval(() => {
            progress += Math.random() * 15;
            if (progress >= 100) {
                progress = 100;
                clearInterval(interval);
            }
            progressBar.style.width = progress + '%';
        }, 200);
    }
    
    // Start loading progress
    updateLoadingProgress();
    
    // Add cyber grid animation
    function initializeCyberGrid() {
        const gridOverlay = document.querySelector('.grid-overlay');
        if (!gridOverlay) return;
        
        // Add dynamic grid lines
        for (let i = 0; i < 5; i++) {
            const gridLine = document.createElement('div');
            gridLine.className = 'dynamic-grid-line';
            gridLine.style.cssText = `
                position: absolute;
                background: linear-gradient(90deg, transparent, var(--accent-blue), transparent);
                height: 1px;
                width: 100%;
                top: ${Math.random() * 100}%;
                opacity: ${Math.random() * 0.3 + 0.1};
                animation: gridLineMove ${Math.random() * 10 + 5}s linear infinite;
                animation-delay: ${Math.random() * 5}s;
            `;
            
            gridOverlay.appendChild(gridLine);
        }
        
        // Add CSS for dynamic grid lines
        const style = document.createElement('style');
        style.textContent = `
            @keyframes gridLineMove {
                0% { transform: translateX(-100%); opacity: 0; }
                50% { opacity: 0.5; }
                100% { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    }
    
    // Initialize cyber grid
    initializeCyberGrid();
    
    // Add cyber radar sweep effect
    function initializeRadarSweep() {
        const radarSweep = document.querySelector('.radar-sweep-bg');
        if (!radarSweep) return;
        
        // Create additional radar sweeps
        for (let i = 0; i < 3; i++) {
            const sweep = document.createElement('div');
            sweep.className = 'radar-sweep-extra';
            sweep.style.cssText = `
                position: absolute;
                top: 50%;
                left: 50%;
                width: ${400 + i * 100}px;
                height: ${400 + i * 100}px;
                border: 1px solid rgba(0, 212, 255, ${0.2 - i * 0.05});
                border-radius: 50%;
                transform: translate(-50%, -50%);
                animation: radarSweepExtra ${6 + i * 2}s linear infinite;
                animation-delay: ${i * 2}s;
            `;
            
            radarSweep.parentNode.appendChild(sweep);
        }
        
        // Add CSS for extra radar sweeps
        const style = document.createElement('style');
        style.textContent = `
            @keyframes radarSweepExtra {
                0% {
                    transform: translate(-50%, -50%) scale(0.3);
                    opacity: 0.6;
                }
                100% {
                    transform: translate(-50%, -50%) scale(2);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
    
    // Initialize radar sweep
    initializeRadarSweep();
    
    console.log('HaWk website initialized successfully! 🦅');
});

// Add global utility functions
window.HaWkUtils = {
    // Smooth scroll to element
    scrollToElement: function(elementId, offset = 70) {
        const element = document.getElementById(elementId);
        if (element) {
            const elementTop = element.offsetTop - offset;
            window.scrollTo({
                top: elementTop,
                behavior: 'smooth'
            });
        }
    },
    
    // Add cyber effect to element
    addCyberEffect: function(element, effectType = 'glow') {
        if (effectType === 'glow') {
            element.style.boxShadow = '0 0 20px var(--accent-blue)';
            element.style.transition = 'box-shadow 0.3s ease';
        }
    },
    
    // Remove cyber effect from element
    removeCyberEffect: function(element) {
        element.style.boxShadow = '';
    }
};
