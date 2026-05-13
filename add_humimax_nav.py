import os

html_files = ['index.html', 'entomax.html', 'humimax.html', 'nutriquel.html', 'potamax.html', 'sulphomax.html']
old_str = '<li><a href="./entomax.html" class="dropdown-link">EntoMax™</a></li>'
new_str = '<li><a href="./entomax.html" class="dropdown-link">EntoMax™</a></li>\n                            <li><a href="./humimax.html" class="dropdown-link">HumiMax™</a></li>'

for f in html_files:
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Prevent double adding
        if 'href="./humimax.html" class="dropdown-link"' not in content:
            content = content.replace(old_str, new_str)
            
            with open(f, 'w', encoding='utf-8') as file:
                file.write(content)
            print(f"Added HumiMax to {f}")
