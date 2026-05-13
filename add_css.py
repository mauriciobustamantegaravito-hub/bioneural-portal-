import os

def append_humimax_css():
    file_path = "styles-products.css"
    css = """
/* ── HUMIMAX THEME ── */
[data-theme="humimax"] {
    --bg-main: #14110A; 
    --bg-secondary: #0D0A06;
    --bg-glass: rgba(30, 20, 10, 0.4);
    
    --grad-main: linear-gradient(135deg, #FFB347 0%, #D97706 100%);
    --grad-glow: radial-gradient(circle at center, rgba(217, 119, 6, 0.25) 0%, transparent 60%);
    --glow-color: rgba(217, 119, 6, 0.6);
    
    --accent-light: #FFD285;
    --accent-dark: #A65A04;
    --text-primary: #FEF3C7;
    --text-secondary: #D4B692;
}
[data-theme="humimax"] .title-line {
    background: linear-gradient(135deg, #FEF3C7 30%, #D97706 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
[data-theme="humimax"] .title-sup { color: #D97706; -webkit-text-fill-color: #D97706; }
[data-theme="humimax"] .hero::before {
    background: radial-gradient(circle at center, rgba(30, 20, 10, 0.8) 0%, #0D0A06 100%);
}
[data-theme="humimax"] .hero-vignette {
    background: radial-gradient(ellipse at center, transparent 30%, #0D0A06 90%);
}
[data-theme="humimax"] .science-bg {
    background: radial-gradient(circle at right 40%, rgba(217, 119, 6, 0.08) 0%, transparent 60%);
}
[data-theme="humimax"] .cta-banner-bg::before {
    background: radial-gradient(circle at right, rgba(217, 119, 6, 0.15) 0%, transparent 70%);
}
"""
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(css)

append_humimax_css()
