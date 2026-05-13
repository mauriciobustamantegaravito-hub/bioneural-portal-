import os
import re

product_pages = ['entomax.html', 'nutriquel.html', 'potamax.html']

for page in product_pages:
    if not os.path.exists(page): continue
    
    with open(page, 'r', encoding='utf-8') as f:
        content = f.read()

    # Feature List Replacements
    content = re.sub(r'Envases de 1L, 4L \(Galón\) y Caneca de 20L\.', 'Presentación exclusiva en Caneca de 20L.', content)
    content = re.sub(r'Envases de 1L, Galón y Caneca de 20L\.', 'Presentación exclusiva en Caneca de 20L.', content)
    content = re.sub(r'Envases de 1L, 4L \(Galón\) y Caneca de 20L', 'Presentación exclusiva en Caneca de 20L', content)
    
    # Text in Presentation list
    content = re.sub(r'1 L, Galón \(4 L\) y Caneca de 20 L', 'Caneca de 20 Litros', content)
    content = re.sub(r'1 L, Galón y Caneca de 20 L', 'Caneca de 20 Litros', content)
    
    # Catch-all in the table body specifically:
    content = re.sub(r'<td>1L, Galón y Caneca de 20L</td>', '<td>Caneca de 20 Litros</td>', content)
    content = re.sub(r'<td>1 L, 4 L \(Galón\) y Caneca de 20 L</td>', '<td>Caneca de 20 Litros</td>', content)

    # In "Presentación" td:
    content = re.sub(r'<tr><td>Presentación</td><td>1 L, Galón \(4 L\) y Caneca de 20 L</td></tr>', '<tr><td>Presentación</td><td>Caneca de 20 Litros</td></tr>', content)
    content = re.sub(r'<tr><td>Presentación</td><td>1 L, Galón y Caneca de 20 L</td></tr>', '<tr><td>Presentación</td><td>Caneca de 20 Litros</td></tr>', content)

    with open(page, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Standardized presentations in {page}")
