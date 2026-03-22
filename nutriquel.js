// Nutriquel-Max - Bioluminescent Roots Network
const canvas = document.getElementById('heroCanvas');
const ctx = canvas.getContext('2d');
let w, h;
let rootsArray = [];
const maxRoots = 45; // Límite de raíces en pantalla para rendimiento

function initCanvas() {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    rootsArray = [];
    
    // Iniciar las primeras raíces desde abajo
    for (let i = 0; i < (w < 768 ? 5 : 10); i++) {
        spawnRoot();
    }
}

function spawnRoot(parentX, parentY, parentAngle) {
    if (rootsArray.length > maxRoots) return;

    // Si no hay padre, nace desde abajo
    const originX = parentX !== undefined ? parentX : Math.random() * w;
    const originY = parentY !== undefined ? parentY : h + 10;
    
    // Si no hay ángulo, apunta hacia arriba (± cierta variación)
    const angle = parentAngle !== undefined 
        ? parentAngle + (Math.random() - 0.5) * 1.5 
        : -Math.PI / 2 + (Math.random() - 0.5);

    // Paleta: Cian eléctrico o Dorado
    const isCyan = Math.random() > 0.4;
    const color = isCyan ? 'rgba(18, 164, 108, 0.85)' : 'rgba(212, 175, 55, 0.85)';
    
    rootsArray.push(new Root(originX, originY, angle, color));
}

class Root {
    constructor(x, y, angle, color) {
        this.x = x;
        this.y = y;
        this.angle = angle;
        this.speed = Math.random() * 1.5 + 0.5;
        this.size = Math.random() * 2 + 0.5;
        this.color = color;
        this.history = [{x: this.x, y: this.y}];
        this.life = 0;
        this.maxLife = Math.random() * 150 + 100;
        this.opacity = 1;
        this.dead = false;
    }

    draw() {
        if (this.history.length < 2) return;
        
        ctx.beginPath();
        ctx.moveTo(this.history[0].x, this.history[0].y);
        for (let i = 1; i < this.history.length; i++) {
            ctx.lineTo(this.history[i].x, this.history[i].y);
        }
        
        ctx.strokeStyle = this.color.replace('0.85', this.opacity.toFixed(2));
        ctx.lineWidth = this.size;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        
        // Efecto biológico de brillo
        ctx.shadowBlur = 10;
        ctx.shadowColor = this.color;
        
        ctx.stroke();
        
        // Reset shadow para no afectar el rendimiento general
        ctx.shadowBlur = 0;
    }

    update() {
        if (this.dead) return;

        // Movimiento curvo aleatorio (Crecimiento orgánico de raíz)
        this.angle += (Math.random() - 0.5) * 0.2;
        this.x += Math.cos(this.angle) * this.speed;
        this.y += Math.sin(this.angle) * this.speed;
        
        this.history.push({x: this.x, y: this.y});
        this.life++;

        // Ramificación (1% de chance por frame)
        if (Math.random() < 0.015 && this.life < this.maxLife * 0.8) {
            spawnRoot(this.x, this.y, this.angle);
        }

        // Muerte de la rama
        if (this.life > this.maxLife || this.x < 0 || this.x > w || this.y < 0) {
            this.opacity -= 0.02; // Fade out suave
            if (this.opacity <= 0) {
                this.dead = true;
            }
        }
    }
}

function animate() {
    requestAnimationFrame(animate);
    ctx.clearRect(0, 0, w, h);
    
    // Modo de fusión luminoso
    ctx.globalCompositeOperation = 'screen';
    
    let activeRoots = 0;
    for (let i = 0; i < rootsArray.length; i++) {
        rootsArray[i].update();
        rootsArray[i].draw();
        if (!rootsArray[i].dead) activeRoots++;
    }
    
    // Limpieza de memoria (raíces muertas)
    rootsArray = rootsArray.filter(root => !root.dead);
    
    // Repoblar si se acaban las raíces activas
    if (activeRoots < (w < 768 ? 3 : 6) && Math.random() < 0.05) {
        spawnRoot();
    }
    
    ctx.globalCompositeOperation = 'source-over';
}

window.addEventListener('resize', () => {
    initCanvas();
});

// Scroll Reveal
const reveals = document.querySelectorAll('.reveal-up, .reveal-left, .reveal-right');
const observerOptions = { root: null, rootMargin: '0px', threshold: 0.15 };
const observer = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);
reveals.forEach(reveal => observer.observe(reveal));

// Counters
const stats = document.querySelectorAll('.stat-number');
let countDone = false;
window.addEventListener('scroll', () => {
    if (countDone) return;
    const statsSection = document.querySelector('.hero-stats');
    if (!statsSection) return;
    const pos = statsSection.getBoundingClientRect().top;
    if (pos < window.innerHeight - 50) {
        stats.forEach(stat => {
            const updateCount = () => {
                const target = +stat.getAttribute('data-target');
                const count = +stat.innerText;
                const inc = target / 30;
                if (count < target) {
                    stat.innerText = Math.ceil(count + inc);
                    setTimeout(updateCount, 40);
                } else stat.innerText = target;
            };
            updateCount();
        });
        countDone = true;
    }
});

// Header Scrolled
const header = document.getElementById('header');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) header.classList.add('scrolled');
    else header.classList.remove('scrolled');
});

// Mobile menu
const menuToggle = document.getElementById('menuToggle');
const nav = document.getElementById('nav');
menuToggle.addEventListener('click', () => {
    menuToggle.classList.toggle('active');
    nav.classList.toggle('open');
});

// Accordion
document.querySelectorAll('.accordion-header').forEach(button => {
    button.addEventListener('click', () => {
        const accordionContent = button.nextElementSibling;
        const isOpen = button.getAttribute('aria-expanded') === 'true';
        document.querySelectorAll('.accordion-header').forEach(btn => {
            btn.setAttribute('aria-expanded', 'false');
            btn.nextElementSibling.classList.remove('open');
        });
        if (!isOpen) {
            button.setAttribute('aria-expanded', 'true');
            accordionContent.classList.add('open');
        }
    });
});

initCanvas();
animate();
