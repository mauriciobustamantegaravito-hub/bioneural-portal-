import os
from PIL import Image

def process_image(filepath, outpath):
    try:
        img = Image.open(filepath).convert("RGBA")
        datas = img.getdata()
        
        newData = []
        for item in datas:
            # item is (R, G, B, A)
            r, g, b, a = item[0], item[1], item[2], item[3]
            
            # Identify fake transparency grid: dark grey 15..35, light grey 25..55
            # Or plain black (0,0,0)
            
            # Very dark background:
            if r < 40 and g < 40 and b < 40:
                # To avoid hard edges, we can map dark pixels to transparent based on luma
                luma = (r + g + b) / 3
                if luma < 15:
                    newData.append((r, g, b, 0)) # fully transparent
                else:
                    newData.append((r, g, b, int(luma * 4))) # semi transparent
            else:
                newData.append(item)
                
        img.putdata(newData)
        img.save(outpath, "PNG")
        print(f"Saved transparent image to {outpath}")
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

if __name__ == '__main__':
    # Check what the first a few pixels look like to decide what to do
    img = Image.open("logo_bioneural_mejorado.png").convert("RGBA")
    w, h = img.size
    print(f"Size: {w}x{h}")
    colors = set()
    for x in range(10):
        for y in range(10):
            colors.add(img.getpixel((x,y)))
    print("Background corner colors:", colors)
    # process_image("logo_bioneural_mejorado.png", "logo_bioneural_mejorado_alpha.png")
