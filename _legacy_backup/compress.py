from PIL import Image
import os

def compress_image(input_path, output_path, max_size):
    if not os.path.exists(input_path):
        print(f"Skipping {input_path}, not found.")
        return
    try:
        im = Image.open(input_path)
        im.thumbnail(max_size, Image.Resampling.LANCZOS)
        im.save(output_path, "WEBP", quality=80)
        print(f"Compressed {input_path} to {output_path}")
    except Exception as e:
        print(f"Failed to compress {input_path}: {e}")

compress_image("logo header.png", "logo_header.webp", (600, 600))
compress_image("logo_bioneural_favicon_v2.png", "favicon.webp", (180, 180))
compress_image("product_hero.png", "product_hero.webp", (800, 800))
