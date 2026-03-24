from PIL import Image
import os
for base in ["nutriquel_bio", "nutriquel_shock", "nutriquel_stimulant"]:
    # Look for the generated files starting with this base
    for file in os.listdir(r"C:\Users\Usuario\.gemini\antigravity\brain\314dbe46-06eb-47ab-a956-3a0f109d0847"):
        if file.startswith(base) and file.endswith(".png"):
            full_path = os.path.join(r"C:\Users\Usuario\.gemini\antigravity\brain\314dbe46-06eb-47ab-a956-3a0f109d0847", file)
            im = Image.open(full_path)
            im.thumbnail((400, 400), Image.Resampling.LANCZOS)
            dest = f"{base}.webp"
            im.save(dest, "WEBP", quality=80)
            print("Compressed", dest)
