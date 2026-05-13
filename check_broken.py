import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]
assets_dir = 'assets'

broken_links = {}

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all src and srcset
    src_matches = re.findall(r'src="(.*?)"', content)
    srcset_matches = re.findall(r'srcset="(.*?)"', content)
    
    all_links = set(src_matches + srcset_matches)
    
    for link in all_links:
        # Ignore external links or empty
        if not link or link.startswith('http') or link.startswith('#'):
            continue
            
        # check if it exists
        if not os.path.exists(link):
            if html_file not in broken_links:
                broken_links[html_file] = []
            broken_links[html_file].append(link)

print("Broken links found:")
for file, links in broken_links.items():
    print(f"{file}:")
    for link in links:
        print(f"  - {link}")
