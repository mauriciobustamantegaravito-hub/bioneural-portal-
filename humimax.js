// PotaMax - Hero Fluid Particles Animation
const canvas = document.getElementById('heroCanvas');
const ctx = canvas.getContext('2d');
let particlesArray = [];
let w, h;

const elementsList = ['Fe', 'P', 'C', 'Ca', 'Mg', 'Zn', 'Mn'];

function initCanvas() {
    w = canvas.width = window.innerWidth * 0.6; // For desktop hero
    if (window.innerWidth <= 820) w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    particlesArray = [];
    const numberOfParticles = (w * h) / 25000; // Fewer particles because they are bigger now
    
    for (let i = 0; i < numberOfParticles; i++) {
        const size = (Math.random() * 10) + 15; // Bigger size to fit text (15 to 25px radius)
        const x = (Math.random() * ((innerWidth - size * 2) - (size * 2)) + size * 2);
        const y = (Math.random() * ((innerHeight - size * 2) - (size * 2)) + size * 2);
        const directionX = (Math.random() * 1) - 0.5;
        const directionY = (Math.random() * 1) - 0.5;
        const colorBase = '217, 119, 6'; // Amber/Dorado
        const element = elementsList[Math.floor(Math.random() * elementsList.length)];
        
        particlesArray.push(new Particle(x, y, directionX, directionY, size, colorBase, element));
    }
}

const mouse = { x: null, y: null, radius: 150 };
window.addEventListener('mousemove', (event) => {
    mouse.x = event.x;
    mouse.y = event.y;
});
window.addEventListener('mouseout', () => {
    mouse.x = undefined;
    mouse.y = undefined;
});

class Particle {
    constructor(x, y, directionX, directionY, size, colorBase, element) {
        this.x = x; this.y = y;
        this.directionX = directionX; this.directionY = directionY;
        this.size = size; 
        this.colorBase = colorBase;
        this.element = element;
        this.randomOpacity = Math.random() * 0.5 + 0.3; // 0.3 to 0.8
    }
    draw() {
        // Draw the outer ring
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2, false);
        ctx.strokeStyle = `rgba(${this.colorBase}, ${this.randomOpacity})`;
        ctx.lineWidth = 1.5;
        ctx.stroke();
        
        // Draw the inner chemical symbol
        ctx.fillStyle = `rgba(${this.colorBase}, ${this.randomOpacity + 0.2})`;
        ctx.font = `600 ${this.size * 0.85}px 'Montserrat', sans-serif`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(this.element, this.x, this.y);
    }
    update() {
        if (this.x > canvas.width || this.x < 0) this.directionX = -this.directionX;
        if (this.y > canvas.height || this.y < 0) this.directionY = -this.directionY;
        let dx = mouse.x - this.x;
        let dy = mouse.y - this.y;
        let distance = Math.sqrt(dx*dx + dy*dy);
        if (distance < mouse.radius + this.size){
            if (mouse.x < this.x && this.x < canvas.width - this.size * 10) this.x += 2;
            if (mouse.x > this.x && this.x > this.size * 10) this.x -= 2;
            if (mouse.y < this.y && this.y < canvas.height - this.size * 10) this.y += 2;
            if (mouse.y > this.y && this.y > this.size * 10) this.y -= 2;
        }
        this.x += this.directionX * 0.5;
        this.y += this.directionY * 0.5;
        this.draw();
    }
}

function connect() {
    let opacityValue = 1;
    for (let a = 0; a < particlesArray.length; a++) {
        for (let b = a; b < particlesArray.length; b++) {
            let distance = ((particlesArray[a].x - particlesArray[b].x) * (particlesArray[a].x - particlesArray[b].x))
            + ((particlesArray[a].y - particlesArray[b].y) * (particlesArray[a].y - particlesArray[b].y));
            if (distance < (canvas.width/7) * (canvas.height/7)) {
                opacityValue = 1 - (distance/20000);
                ctx.strokeStyle = `rgba(166, 90, 4, ${opacityValue})`; // Azul metálico
                ctx.lineWidth = 1;
                ctx.beginPath();
                ctx.moveTo(particlesArray[a].x, particlesArray[a].y);
                ctx.lineTo(particlesArray[b].x, particlesArray[b].y);
                ctx.stroke();
            }
        }
    }
}

function animate() {
    requestAnimationFrame(animate);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let i = 0; i < particlesArray.length; i++) {
        particlesArray[i].update();
    }
    connect();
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
