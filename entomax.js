document.addEventListener('DOMContentLoaded', () => {
    try {
        // ══════════════════════════════════
        // GLOBAL EFFECTS (Opcional, sin canvas o minimalista)
        // ══════════════════════════════════
        // Para EntoMax haremos que GlobalParticles sean polvos/esporas sutiles
        const globalCanvas = document.getElementById('globalCanvas');
        if (globalCanvas) {
            const globalCtx = globalCanvas.getContext('2d');
            let globalParticles = [];
            
            function resizeGlobalCanvas() {
                globalCanvas.width = window.innerWidth;
                globalCanvas.height = window.innerHeight;
            }

            class GlobalSpore {
                constructor() {
                    this.x = Math.random() * globalCanvas.width;
                    this.y = Math.random() * globalCanvas.height;
                    this.size = Math.random() * 1.5 + 0.5;
                    this.vx = (Math.random() - 0.5) * 0.2;
                    this.vy = (Math.random() - 0.5) * 0.2;
                }
                update() {
                    this.x += this.vx; this.y += this.vy;
                    if(this.x < 0) this.x = globalCanvas.width;
                    if(this.x > globalCanvas.width) this.x = 0;
                    if(this.y < 0) this.y = globalCanvas.height;
                    if(this.y > globalCanvas.height) this.y = 0;
                }
                draw() {
                    globalCtx.beginPath();
                    globalCtx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                    globalCtx.fillStyle = `rgba(27, 94, 32, 0.15)`;
                    globalCtx.fill();
                }
            }
            
            window.addEventListener('resize', resizeGlobalCanvas);
            resizeGlobalCanvas();
            for(let i=0; i<40; i++) globalParticles.push(new GlobalSpore());
            
            function animateGlobal() {
                globalCtx.clearRect(0,0,globalCanvas.width,globalCanvas.height);
                globalParticles.forEach(p => { p.update(); p.draw(); });
                requestAnimationFrame(animateGlobal);
            }
            animateGlobal();
        }

        // ══════════════════════════════════
        // HERO CANVAS: HEXAGONAL ORGANIC SHIELD
        // ══════════════════════════════════
        const heroCanvas = document.getElementById('heroCanvas');
        if (heroCanvas) {
            const hCtx = heroCanvas.getContext('2d');
            let hexagons = [];
            const hexRadius = 35; // Size of hexagons
            let mouse = { x: -1000, y: -1000, active: false };

            function resizeHeroCanvas() {
                const heroSection = document.getElementById('hero');
                heroCanvas.width = heroSection ? heroSection.offsetWidth : window.innerWidth;
                heroCanvas.height = heroSection ? heroSection.offsetHeight : window.innerHeight;
                initHexagons();
            }

            window.addEventListener('resize', resizeHeroCanvas);
            
            heroCanvas.addEventListener('mousemove', (e) => {
                const rect = heroCanvas.getBoundingClientRect();
                mouse.x = e.clientX - rect.left;
                mouse.y = e.clientY - rect.top;
                mouse.active = true;
            });
            heroCanvas.addEventListener('mouseleave', () => {
                mouse.active = false;
                mouse.x = -1000; mouse.y = -1000;
            });

            // Geometry helper for hexagon
            function drawHexagon(x, y, radius, color, lineWidth, fillOpacity) {
                hCtx.beginPath();
                for (let i = 0; i < 6; i++) {
                    const angle = (Math.PI / 3) * i + (Math.PI / 6); // Pointy top
                    const px = x + radius * Math.cos(angle);
                    const py = y + radius * Math.sin(angle);
                    if (i === 0) hCtx.moveTo(px, py);
                    else hCtx.lineTo(px, py);
                }
                hCtx.closePath();
                hCtx.strokeStyle = color;
                hCtx.lineWidth = lineWidth;
                hCtx.stroke();
                
                if (fillOpacity > 0) {
                    hCtx.fillStyle = color.replace(')', `, ${fillOpacity})`).replace('rgb', 'rgba');
                    hCtx.fill();
                }
            }

            class HexCell {
                constructor(cx, cy) {
                    this.baseX = cx;
                    this.baseY = cy;
                    this.x = cx;
                    this.y = cy;
                    this.baseRadius = hexRadius * 0.95;
                    this.currentRadius = this.baseRadius;
                    this.colorValue = 0; // 0 = green, 1 = orange
                    this.angleOff = Math.random() * Math.PI * 2;
                }

                update(time) {
                    // Slight organic floating
                    this.x = this.baseX + Math.cos(time * 0.001 + this.angleOff) * 5;
                    this.y = this.baseY + Math.sin(time * 0.001 + this.angleOff) * 5;

                    let targetRadius = this.baseRadius;
                    let targetColor = 0;
                    
                    if (mouse.active) {
                        const dx = this.baseX - mouse.x;
                        const dy = this.baseY - mouse.y;
                        const dist = Math.sqrt(dx * dx + dy * dy);
                        
                        const interactionRadius = 250;
                        if (dist < interactionRadius) {
                            // React by shrinking (repulsion / shielding) and turning orange
                            const factor = 1 - (dist / interactionRadius);
                            targetRadius = this.baseRadius * (1 - factor * 0.5);
                            targetColor = factor; // 0 to 1
                        }
                    }

                    // Smooth transition
                    this.currentRadius += (targetRadius - this.currentRadius) * 0.1;
                    this.colorValue += (targetColor - this.colorValue) * 0.1;
                }

                draw() {
                    // Verde Botánico: rgb(27, 94, 32)
                    // Naranja Alerta: rgb(255, 152, 0)
                    const r = Math.floor(27 + (255 - 27) * this.colorValue);
                    const g = Math.floor(94 + (152 - 94) * this.colorValue);
                    const b = Math.floor(32 + (0 - 32) * this.colorValue);

                    const baseOpacity = 0.1 + (0.4 * this.colorValue);
                    const colorStr = `rgb(${r}, ${g}, ${b})`;
                    
                    drawHexagon(this.x, this.y, this.currentRadius, colorStr, 1.5, baseOpacity);
                    
                    // Draw inner core if highly reactive
                    if (this.colorValue > 0.2) {
                        drawHexagon(this.x, this.y, this.currentRadius * 0.4, colorStr, 1, this.colorValue * 0.8);
                    }
                }
            }

            function initHexagons() {
                hexagons = [];
                // Calculate grid
                const hexWidth = Math.sqrt(3) * hexRadius;
                const hexHeight = 2 * hexRadius;
                
                const cols = Math.ceil(heroCanvas.width / hexWidth) + 1;
                const rows = Math.ceil(heroCanvas.height / (hexHeight * 0.75)) + 1;

                for (let row = 0; row < rows; row++) {
                    for (let col = 0; col < cols; col++) {
                        let cx = col * hexWidth;
                        let cy = row * hexHeight * 0.75;
                        
                        if (row % 2 !== 0) {
                            cx += hexWidth / 2;
                        }
                        
                        // Solo dibujamos los que están hacia la izquierda o dispersos (fade out a la derecha)
                        // Para darle espacio al texto
                        const distanceFromLeft = cx / heroCanvas.width;
                        if (Math.random() > distanceFromLeft * 0.8) {
                            hexagons.push(new HexCell(cx, cy));
                        }
                    }
                }
            }

            resizeHeroCanvas();

            function animateHero(time) {
                // Blur trail
                hCtx.fillStyle = 'rgba(5, 10, 7, 0.15)'; // Deep dark background
                hCtx.fillRect(0, 0, heroCanvas.width, heroCanvas.height);
                
                hexagons.forEach(hex => {
                    hex.update(time);
                    hex.draw();
                });
                
                requestAnimationFrame(animateHero);
            }
            requestAnimationFrame(animateHero);
        }

        // ══════════════════════════════════
        // UI AND SCROLL LOGIC
        // ══════════════════════════════════
        const header = document.getElementById('header');
        const menuToggle = document.getElementById('menuToggle');
        const nav = document.getElementById('nav');
        const dropdownToggle = document.querySelector('.dropdown-toggle');
        const dropdownMenu = document.querySelector('.dropdown-menu');

        if (dropdownToggle && dropdownMenu) {
            dropdownToggle.addEventListener('click', (e) => {
                e.preventDefault();
                dropdownMenu.classList.toggle('active');
            });
            document.addEventListener('click', (e) => {
                if(!e.target.closest('.nav-dropdown')) {
                    dropdownMenu.classList.remove('active');
                }
            });
        }

        window.addEventListener('scroll', () => {
            if (header) {
                if (window.scrollY > 50) header.classList.add('scrolled');
                else header.classList.remove('scrolled');
            }
            
            const sections = document.querySelectorAll('section[id]');
            const navLinks = document.querySelectorAll('.nav-link[data-section]');
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.pageYOffset >= (sectionTop - sectionHeight / 3)) {
                    current = section.getAttribute('id');
                }
            });
            navLinks.forEach(link => {
                link.classList.remove('active');
                if (link.dataset.section === current) {
                    link.classList.add('active');
                }
            });
        });

        if (menuToggle && nav) {
            menuToggle.addEventListener('click', () => {
                const isExpanded = menuToggle.getAttribute('aria-expanded') === 'true';
                menuToggle.setAttribute('aria-expanded', !isExpanded);
                nav.classList.toggle('active');
                document.body.style.overflow = isExpanded ? 'auto' : 'hidden'; 
            });
        }

        const navLinksArr = document.querySelectorAll('.nav-link[data-section]');
        navLinksArr.forEach(link => {
            link.addEventListener('click', () => {
                if(menuToggle && nav && !link.classList.contains('dropdown-toggle')) {
                    menuToggle.setAttribute('aria-expanded', 'false');
                    nav.classList.remove('active');
                    document.body.style.overflow = 'auto';
                }
            });
        });

        // ══════════════════════════════════
        // REVEAL ANIMATIONS AND COUNTERS
        // ══════════════════════════════════
        const numbers = document.querySelectorAll('.stat-number');
        let hasAnimated = false;
        function animateNumbers() {
            if (hasAnimated) return;
            numbers.forEach(num => {
                const target = parseInt(num.getAttribute('data-target'));
                const duration = 2000;
                const step = Math.max(1, target / (duration / 16));
                let current = 0;
                const updateNumber = () => {
                    current += step;
                    if (current < target) {
                        num.innerText = Math.floor(current);
                        requestAnimationFrame(updateNumber);
                    } else {
                        num.innerText = target;
                    }
                };
                updateNumber();
            });
            hasAnimated = true;
        }

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    if (entry.target.classList.contains('hero-stats')) {
                        animateNumbers();
                    }
                }
            });
        }, { threshold: 0.1, rootMargin: "0px 0px -50px 0px" });

        document.querySelectorAll('.reveal-up, .reveal-left, .reveal-right, .hero-stats').forEach(el => {
            observer.observe(el);
        });

        // Accordion
        const accordionHeaders = document.querySelectorAll('.accordion-header');
        accordionHeaders.forEach(header => {
            header.addEventListener('click', () => {
                const item = header.parentElement;
                const wasActive = item.classList.contains('active');
                document.querySelectorAll('.accordion-item').forEach(acc => {
                    acc.classList.remove('active');
                    if(acc.querySelector('.accordion-header')) acc.querySelector('.accordion-header').setAttribute('aria-expanded', 'false');
                });
                if (!wasActive) {
                    item.classList.add('active');
                    header.setAttribute('aria-expanded', 'true');
                }
            });
        });
        
    } catch(err) {
        console.error("Error in EntoMax JS Execution:", err);
    }
});
