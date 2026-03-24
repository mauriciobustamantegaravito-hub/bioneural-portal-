import os
import glob
from PIL import Image

# Original files from Gemini brain directory
brain_dir = r"C:\Users\Usuario\.gemini\antigravity\brain\314dbe46-06eb-47ab-a956-3a0f109d0847"
target_dir = r"C:\Users\Usuario\Downloads\sulphomax"

# Mappings of base name prefix to desired final webp name
file_mappings = {
    "entomax_hero_neem": "entomax_hero.webp",
    "entomax_shield": "entomax_shield.webp",
    "entomax_cycle": "entomax_cycle.webp",
    "entomax_bottle": "entomax_bottle.webp"
}

def compress_image(src_path, dest_name, size=None):
    dest_path = os.path.join(target_dir, dest_name)
    try:
        with Image.open(src_path) as img:
            # Convert to RGB if it has alpha and we're saving to WebP (WebP supports alpha but ensuring RGB or RGBA)
            if img.mode not in ('RGB', 'RGBA'):
                img = img.convert('RGBA')
            
            if size:
                img.thumbnail(size, Image.Resampling.LANCZOS)
                
            img.save(dest_path, "WEBP", quality=85, method=6)
            print(f"Saved: {dest_name} ({os.path.getsize(dest_path) // 1024} KB)")
    except Exception as e:
        print(f"Error processing {src_path}: {e}")

# Process
for prefix, final_name in file_mappings.items():
    # Find the latest file matching the prefix
    search_pattern = os.path.join(brain_dir, f"{prefix}*.png")
    matches = glob.glob(search_pattern)
    
    if matches:
        # Sort by modification time to get the newest
        latest_file = max(matches, key=os.path.getmtime)
        
        # Decide size constraint based on type
        size = (800, 800)
        if "hero" in prefix or "bottle" in prefix:
            size = (1200, 1200) # Keep bigger for main display
        
        compress_image(latest_file, final_name, size)
    else:
        print(f"File pattern {prefix}*.png not found in brain.")
