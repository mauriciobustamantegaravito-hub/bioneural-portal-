# Sulphomax Landing Page - Especificación Técnica y Visual

## 1. CONTEXTO DEL PROYECTO

**Producto:** Sulphomax™ - Solución Bioracional Avanzada  
**Empresa:** Bio Neural Solutions  
**Sector:** Biotecnología Agrícola y Regeneración de Suelos  
**Objetivo:** Landing page premium que transmita innovación científica, confianza y efectividad

## 2. IDENTIDAD VISUAL Y ESTÉTICA

### Concepto Visual
"Biotecnología de Precisión" - Fusión entre naturaleza orgánica y ciencia avanzada. Estética premium que evoca laboratorio de élite + campos vibrantes.

### Paleta de Colores (ESTRICTA - NO AZUL/PÚRPURA)

**Colores Primarios:**
- Verde Bosque Profundo: #1A4D2E (principal)
- Verde Militar Oscuro: #0D2818 (fondos)
- Dorado Premium: #D4AF37 (acentos CTA)
- Oro Brillante: #FFD700 (highlights)

**Colores Secundarios:**
- Blanco Puro: #FFFFFF (textos sobre oscuro)
- Gris Antracita: #2C2C2C (textos sobre claro)
- Verde Esmeralda: #2E8B57 (acentos secundarios)
- Crema Cálido: #F5F5DC (fondos alternos)

**Colores de Efecto:**
- Cian Bioluminiscente: #00FFCC (efectos de energía/partículas)
- Verde Neón Sutil: #39FF14 (destellos científicos)
- Dorado Translúcido: rgba(212, 175, 55, 0.2) (overlays)

### Tipografía

**Sistema de Escalado:**
```
H1 (Hero Title): 72px / 4.5rem - Bold - Tracking: -2px
H2 (Section Titles): 48px / 3rem - Bold - Tracking: -1px
H3 (Subsections): 32px / 2rem - SemiBold
Body Large: 20px / 1.25rem - Regular
Body: 16px / 1rem - Regular
Small: 14px / 0.875rem - Regular
```

**Fuentes:**
- Headlines: 'Orbitron' (futurista, tech) o 'Rajdhani' (industrial, clean)
- Body: 'Inter' o 'Roboto' (legibilidad)
- Accent: 'Space Mono' (monoespaciado para datos técnicos)

## 3. HERO SECTION (CRÍTICO - PRIORIDAD MÁXIMA)

### Estrategia: VIDEO-LED HERO

**Video Background:**
- **Resolución Mínima:** 1920x1080 (1080p)
- **Duración:** 10 segundos loop perfecto
- **Prompt Cinematográfico (CRÍTICO):**
  ```
  "Cinematic agricultural biotechnology scene, shot on Arri Alexa with 35mm lens at f/1.8, 
  shallow depth of field, slow-motion footage of vibrant green crop leaves with water droplets, 
  microscopic view transitioning to macro agricultural field, golden hour lighting, 
  hyper-realistic textures, volumetric god rays through foliage, 8K resolution, 
  professional color grading with teal and orange tones shifted to green and gold, 
  atmospheric mist, bioluminescent particles floating, science meets nature aesthetic"
  ```

**Estructura del Hero:**
- Video muted autoplay loop (NO poster image)
- Overlay gradient: linear-gradient(135deg, rgba(13,40,24,0.85), rgba(26,77,46,0.7))
- Título flotante: "SULPHOMAX™" (Orbitron Bold, 72px, tracking -2px)
- Subtítulo: "Bioracional Integral: Escudo y Nutrición Premium"
- Imagen del producto (bidón) flotando con sombra dramática
- Partículas doradas CSS animadas
- CTA dual: Botón primario dorado + secundario outline

**Fallback (NO placeholder image):**
- Background color: #0D2818
- Gradient estático si video falla

## 4. ESTRUCTURA DE CONTENIDO

### Secciones (En orden):

1. **Header Sticky**
   - Logo Bio Neural Solutions (usar archivo proporcionado)
   - Navegación: Inicio | Producto | Beneficios | Ciencia | Ficha Técnica | Contacto
   - CTA: "SOLICITAR COTIZACIÓN" (dorado)
   - Selector idioma (ESP)

2. **Hero Section** (descrito arriba)

3. **Beneficios Grid** (3 columnas)
   - Card 1: 🛡️ Fitoprotección Avanzada
   - Card 2: ⚡ Potenciador Fisiológico
   - Card 3: 🌱 Nutrición Directa
   - Iconos SVG dorados custom
   - Hover effect: lift + glow

4. **Ciencia Section** (fondo oscuro)
   - Título: "La Ciencia Detrás de Sulphomax"
   - Visual: Imagen de cadena molecular/ADN en estilo wireframe dorado
   - 3 puntos técnicos con animación fade-in
   - Efecto parallax sutil

5. **Especificaciones Técnicas** (tabla premium)
   - Fondo crema/blanco
   - Tabla con borde dorado
   - Imagen del producto lado derecho
   - Datos: 20L, Polisulfuro de Potasio, etc.

6. **Ficha Técnica Expandible** (accordion)
   - Composición detallada
   - Instrucciones de uso
   - Seguridad y manejo
   - Toggle con animación smooth

7. **Call to Action de Compra** (sección destacada)
   - Fondo verde oscuro con efectos de luz
   - Botón gigante "COMPRAR AHORA"
   - Badges: Envío rápido, Soporte técnico, Garantía

8. **Formulario de Contacto** (diseño limpio)
   - Campos: Nombre, Email, Teléfono, Mensaje
   - Validación frontend
   - Botón "ENVIAR MENSAJE"
   - Fondo blanco/crema

9. **Footer** (verde oscuro)
   - Logo
   - Links legales
   - Placeholder para datos de contacto
   - Copyright Bio Neural Solutions 2026

## 5. SISTEMA DE ANIMACIONES

### Scroll Animations:
- **Fade In Up:** Títulos y cards (delay escalonado)
- **Scale In:** Iconos y badges
- **Slide From Side:** Imágenes de producto
- **Counter Animation:** Números en estadísticas

### Micro-Interactions:
- **Buttons:** Scale 1.05 + glow dorado en hover
- **Cards:** Lift (translateY -8px) + sombra expandida
- **Links:** Underline slide-in desde izquierda
- **Form Inputs:** Border color transition a dorado en focus

### Hero Específico:
- Partículas flotantes CSS (keyframe animation)
- Título con efecto typing opcional
- Producto con rotación Y sutil (3D tilt)

## 6. ASSETS A GENERAR

### Videos (PRIORIDAD):
1. **hero_biotech.mp4** - Hero background (1920x1080, 10s loop)
   - Prompt detallado arriba
   - Output: `C:\Users\Usuario\Downloads\sulphomax\videos\hero_biotech.mp4`

### Imágenes:
1. **molecular_chain.png** - Sección ciencia (1200x800)
   - Prompt: "Golden wireframe molecular structure, DNA helix, biotechnology visualization, dark green background, glowing connections, scientific precision, 8k render"
   
2. **product_hero.png** - Imagen del bidón Sulphomax para hero (800x1200)
   - Prompt: "Professional product photography of 20-liter agricultural chemical container labeled SULPHOMAX, studio lighting, reflective surface, green and gold branding, white background, ultra high resolution, commercial photography quality, shot on Phase One camera"

3. **benefits_shield.png** - Icono fitoprotección (512x512)
   - Prompt: "Minimalist golden shield icon, agricultural protection symbol, clean lines, transparent background, vector style, premium look"

4. **benefits_energy.png** - Icono potenciador (512x512)
   - Prompt: "Minimalist golden lightning bolt inside plant leaf icon, energy symbol, clean lines, transparent background, vector style, premium look"

5. **benefits_nutrition.png** - Icono nutrición (512x512)
   - Prompt: "Minimalist golden seedling sprout icon, nutrition symbol, clean lines, transparent background, vector style, premium look"

### Logos (Ya proporcionados):
- logo_bioneural_mejorado.png
- logo_bioneural_fondo_claro.png
- logo_bioneural_favicon_v2.png

## 7. TECH STACK

**Frontend:**
- HTML5 (semantic markup)
- CSS3 (Custom Properties, Grid, Flexbox, Animations)
- JavaScript Vanilla (ES6+)
  - Intersection Observer para scroll animations
  - Form validation
  - Smooth scroll
  - Mobile menu toggle

**Librerías Inline (CDN):**
- Google Fonts: Orbitron, Inter
- (Opcional) AOS.js para scroll animations (preferir vanilla JS)

**Performance:**
- Lazy loading para imágenes
- Video preload="metadata"
- Critical CSS inline
- Defer non-critical JS

## 8. RESPONSIVE BREAKPOINTS

```css
/* Mobile First */
Base: 320px+
Small: 640px (sm)
Medium: 768px (md)
Large: 1024px (lg)
XLarge: 1280px (xl)
2XLarge: 1536px (2xl)
```

**Hero Adaptativo:**
- Desktop: Video full viewport
- Tablet: Video con height reducido
- Mobile: Video optimizado o fallback a gradient + imagen estática

## 9. DIRECTORIO FINAL

```
C:\Users\Usuario\Downloads\sulphomax\
├── index.html
├── videos\
│   └── hero_biotech.mp4
├── imgs\
│   ├── molecular_chain.png
│   ├── product_hero.png
│   ├── benefits_shield.png
│   ├── benefits_energy.png
│   └── benefits_nutrition.png
├── logo_bioneural_mejorado.png
├── logo_bioneural_fondo_claro.png
└── logo_bioneural_favicon_v2.png
```

## 10. VALIDACIÓN PRE-DEPLOYMENT

**Checklist Playwright:**
- ✓ Video hero carga sin errores 404
- ✓ Todas las imágenes generadas cargan correctamente
- ✓ Logos existentes se muestran
- ✓ No hay errores de consola
- ✓ Página renderiza en <3 segundos
- ✓ Formulario funcional (validación)
- ✓ Responsive en 3 viewports

## 11. DEPLOYMENT

**Comando:**
```bash
deploy tool con dist_dir: C:\Users\Usuario\Downloads\sulphomax
```

**Tipo de Proyecto:** WebApps (landing page interactiva)

---

**Firma de Spec:** Matrix Agent - Sulphomax Premium Landing  
**Fecha:** 2026-03-15  
**Restricción Confirmada:** ✓ NO AZUL/PÚRPURA
