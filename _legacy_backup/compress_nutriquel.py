from PIL import Image
import os
for f in ["nutriquel_roots.png", "nutriquel_chelate.png", "nutriquel_bottle.png"]:
    try:
        im = Image.open(f)
        if "bottle" not in f:
            im.thumbnail((800, 800), Image.Resampling.LANCZOS)
        else:
            im.thumbnail((600, 600), Image.Resampling.LANCZOS)
        im.save(f.replace(".png", ".webp"), "WEBP", quality=80)
        print("Compressed", f)
    except Exception as e:
        print("Error compressing", f, e)
