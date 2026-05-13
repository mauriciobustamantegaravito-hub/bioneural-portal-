import os
import re

product_pages = ['entomax.html', 'humimax.html', 'nutriquel.html', 'potamax.html', 'sulphomax.html']

typewriter_script = """
            <style>@keyframes blink { 50% { border-color: transparent; } }</style>
            <script>
                document.addEventListener('DOMContentLoaded', () => {
                    function setupTypewriter(triggerId, text1, text2) {
                        const trigger = document.getElementById(triggerId);
                        if(!trigger) return;
                        
                        const line1 = trigger.querySelector('.type-line-1');
                        const line2 = trigger.querySelector('.type-line-2');
                        const cursor1 = trigger.querySelector('.cursor-1');
                        const cursor2 = trigger.querySelector('.cursor-2');
                        
                        let i1 = 0, i2 = 0;
                        
                        // Tipeo Línea 1
                        const t1 = setInterval(() => {
                            line1.textContent += text1[i1];
                            i1++;
                            if(i1 === text1.length) {
                                clearInterval(t1);
                                cursor1.style.opacity = '0';
                                cursor1.style.animation = 'none';
                                cursor2.style.opacity = '1';
                                cursor2.style.animation = 'blink 1s infinite';
                                
                                // Tipeo Línea 2
                                setTimeout(() => {
                                    const t2 = setInterval(() => {
                                        line2.textContent += text2[i2];
                                        i2++;
                                        if(i2 === text2.length) {
                                            clearInterval(t2);
                                        }
                                    }, 40); // Velocidad línea 2
                                }, 200);
                            }
                        }, 35); // Velocidad línea 1
                    }
                    
                    setupTypewriter('product-type-trigger', "{line1}", "{line2}");
                });
            </script>
"""

for page in product_pages:
    if not os.path.exists(page): continue
    
    with open(page, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Fix entangled Entomax image
    if page == 'entomax.html':
        content = content.replace('assets/entomax_hero.webp', 'assets/entomax.webp')

    # 2. Add Typewriter effect if not already added
    if 'setupTypewriter' not in content:
        # Regex to find the hero-subtitle content
        match = re.search(r'<p class="hero-subtitle">([\s\S]*?)<br>\s*<em>(.*?)</em>\s*</p>', content)
        if match:
            raw_full = match.group(0)
            line1 = match.group(1).strip()
            line2 = match.group(2).strip()
            
            # Escape quotes if necessary
            line1 = line1.replace('"', '\\"')
            line2 = line2.replace('"', '\\"')
            
            replacement_html = f"""<p class="hero-subtitle" id="product-type-trigger" style="min-height: 60px;">
                <span class="type-line-1"></span><span class="cursor-1" style="border-right: 2px solid rgba(255,255,255,0.8); animation: blink 1s infinite;"></span><br>
                <em><span class="type-line-2"></span><span class="cursor-2" style="border-right: 2px solid rgba(255,255,255,0.8); opacity: 0;"></span></em>
            </p>{typewriter_script.replace('{line1}', line1).replace('{line2}', line2)}"""
            
            content = content.replace(raw_full, replacement_html)

    with open(page, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Processed {page}")
