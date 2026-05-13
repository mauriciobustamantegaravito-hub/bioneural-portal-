import os
import re

product_pages = ['entomax.html', 'humimax.html', 'nutriquel.html', 'potamax.html', 'sulphomax.html']

for page in product_pages:
    if not os.path.exists(page): continue
    
    with open(page, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. STANDARDIZE PRESENTATION TO EXACTLY "Caneca de 20 Litros"
    # For the table td next to Presentación
    content = re.sub(
        r'<tr>\s*<td>Presentación</td>\s*<td>.*?</td>\s*</tr>',
        r'<tr><td>Presentación</td><td>Caneca de 20 Litros</td></tr>',
        content,
        flags=re.IGNORECASE
    )
    
    # For the features list (bullet bullet points)
    # Identify any feature item mentioning "20" "Litros", "L", "bidón", "caneca"
    content = re.sub(
        r'<li class="feature-item"><span class="feature-icon">✦</span>.*?(bidón|caneca|20L|20 L).*?</li>',
        r'<li class="feature-item"><span class="feature-icon">✦</span> Presentación exclusiva en Caneca de 20 Litros.</li>',
        content,
        flags=re.IGNORECASE
    )
    # Handle the 'Humimax' edge case if it had 20L but didn't match the regex perfectly
    content = re.sub(
        r'<li class="feature-item"><span class="feature-icon">✦</span>.*?Caneca de .*?20L.*?</li>',
        r'<li class="feature-item"><span class="feature-icon">✦</span> Presentación exclusiva en Caneca de 20 Litros.</li>',
        content,
        flags=re.IGNORECASE
    )

    # 2. FIX TYPEWRITER OBSERVER (Delay animation until visible)
    # The current setupTypewriter function lacks an IntersectionObserver. We need to replace it.
    
    # We will find the function setupTypewriter(triggerId, text1, text2) { ... } up to the end of the script.
    old_script_pattern = re.compile(
        r'function setupTypewriter\(triggerId, text1, text2\) \{[\s\S]*?const t1 = setInterval([\s\S]*?)35\); // Velocidad línea 1\n\s*\}',
        re.MULTILINE
    )
    
    new_script = """function setupTypewriter(triggerId, text1, text2) {
                        const trigger = document.getElementById(triggerId);
                        if(!trigger) return;
                        
                        const line1 = trigger.querySelector('.type-line-1');
                        const line2 = trigger.querySelector('.type-line-2');
                        const cursor1 = trigger.querySelector('.cursor-1');
                        const cursor2 = trigger.querySelector('.cursor-2');
                        
                        let i1 = 0, i2 = 0;
                        
                        const observer = new IntersectionObserver((entries) => {
                            if(entries[0].isIntersecting) {
                                observer.unobserve(entries[0].target);
                                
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
                        }, { threshold: 0.5 });
                        
                        observer.observe(trigger);
                    }"""
    
    content = old_script_pattern.sub(new_script, content)

    with open(page, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Processed fixes for {page}")
