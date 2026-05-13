import os

def fix_links():
    replacements = {
        'entomax.html': [
            ('assets/entomax_energy.webp', 'assets/benefits_energy.png'),
            ('assets/entomax_bottle.webp', 'assets/entomax.webp')
        ],
        'nutriquel.html': [
            ('assets/nutriquel_nutrition.webp', 'assets/nutriquel_shock_1773983682063.png'),
            ('assets/nutriquel_shield.webp', 'assets/nutriquel_bio_1773983667176.png'),
            ('assets/nutriquel_hero.webp', 'assets/nutriquel.webp') # The actual bottle
        ],
        'potamax.html': [
            ('src="logo_header.webp"', 'src="assets/logo_header.webp"'),
            ('src="potamax_bottle.webp"', 'src="assets/potamax_bottle.webp"'),
            ('srcset="potamax_bottle.webp"', 'srcset="assets/potamax_bottle.webp"')
        ],
        'sulphomax.html': [
            ('src="logo_header.webp"', 'src="assets/logo_header.webp"'),
            ('assets/benefits_nutrition.png', 'assets/benefits_nutrition.webp')
        ]
    }

    for filename, reps in replacements.items():
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            for old, new in reps:
                content = content.replace(old, new)
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Fixed {filename}")

fix_links()
