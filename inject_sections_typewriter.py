import os
import re

product_pages = ['entomax.html', 'humimax.html', 'nutriquel.html', 'potamax.html', 'sulphomax.html']

for page in product_pages:
    if not os.path.exists(page): continue
    
    with open(page, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. FIX INICIO LINK
    # Change <a href="#hero" class="nav-link" data-section="hero">Inicio</a>
    # to <a href="./index.html" class="nav-link">Inicio</a>
    content = re.sub(
        r'<a href="#hero"\s+class="nav-link"\s*data-section="hero">Inicio</a>',
        r'<a href="./index.html" class="nav-link">Inicio</a>',
        content
    )
    # Just in case the spaces vary:
    content = re.sub(
        r'<li><a href="#hero".*?>Inicio</a></li>',
        r'<li><a href="./index.html" class="nav-link">Inicio</a></li>',
        content
    )

    # 2. ADD TYPEWRITER TO ALL H2 SECTION TITLES
    # Find all h2.section-title with a <br> inside
    matches = list(re.finditer(r'<h2 class="section-title(?:[^>]*)">(.*?)<br>\s*(.*?)</h2>', content))
    
    # We will accumulate the setupTypewriter JS scripts
    script_injections = []
    
    for i, match in enumerate(matches):
        raw_full = match.group(0)
        line1 = match.group(1).strip()
        line2 = match.group(2).strip()
        
        # If it's already a typewriter structure (has span class="type-line"), skip it
        if "type-line-1" in raw_full:
            continue
            
        trigger_id = f"section-type-trigger-{i+1}"
        
        replacement_html = f"""<h2 class="section-title" id="{trigger_id}" style="min-height: 80px;">
                    <span class="type-line-1"></span><span class="cursor-1" style="border-right: 2px solid currentColor; animation: blink 1s infinite;"></span><br>
                    <span class="type-line-2"></span><span class="cursor-2" style="border-right: 2px solid currentColor; opacity: 0;"></span>
                </h2>"""
                
        content = content.replace(raw_full, replacement_html)
        
        script_injections.append(f"""setupTypewriter('{trigger_id}', "{line1.replace('"', '\\"')}", "{line2.replace('"', '\\"')}");""")

    # We need to inject these setupTypewriter calls into the existing script tag that we added earlier
    # Look for the JS block we injected in the previous step
    # It has: setupTypewriter('product-type-trigger', ...);
    
    if script_injections:
        existing_setup = "setupTypewriter('product-type-trigger',"
        if existing_setup in content:
            # Insert our new ones right after it
            injection_block = "\n                    ".join(script_injections) + "\n                    "
            content = content.replace(
                existing_setup,
                injection_block + existing_setup
            )

    with open(page, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Processed {page}: found {len(matches)} section titles.")
