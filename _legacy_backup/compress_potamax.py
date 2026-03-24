from PIL import Image
import os
def compress_image(input_path, output_path, max_size):
    if not os.path.exists(input_path):
        print(f"Skipping {input_path}, not found.")
        return
    try:
        im = Image.open(input_path)
        im.thumbnail(max_size, Image.Resampling.LANCZOS)
        if im.mode == "RGBA" and not output_path.endswith(".png"): # keep alpha config
           pass
        im.save(output_path, "WEBP", quality=80)
        print(f"Compressed {input_path} to {output_path}")
    except Exception as e:
        print(f"Failed to compress {input_path}: {e}")

compress_image("potamax/potamax1.png", "potamax_hero.webp", (1200, 1200))
compress_image("potamax/potamax galon fondo transparente.png", "potamax_bottle.webp", (800, 800))
compress_image("potamax/potamaxpotamax.png", "potamax_benefits.webp", (1200, 1200))
