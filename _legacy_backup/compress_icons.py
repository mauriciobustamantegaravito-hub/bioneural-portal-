from PIL import Image
import os
for f in ["potamax_uv_shield.png", "potamax_asphyxia.png", "potamax_wash.png"]:
    try:
        im = Image.open(f)
        im.thumbnail((400, 400), Image.Resampling.LANCZOS)
        if im.mode == "RGBA": pass
        im.save(f.replace(".png", ".webp"), "WEBP", quality=80)
        print("Compressed", f)
    except Exception as e:
        print("Error compressing", f, e)

