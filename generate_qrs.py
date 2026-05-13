import qrcode
import os

products = {
    "SULPHOMAX": "https://bioneural-portal.vercel.app/sulphomax.html",
    "POTAMAX": "https://bioneural-portal.vercel.app/potamax.html",
    "NUTRIQUEL": "https://bioneural-portal.vercel.app/nutriquel.html",
    "ENTOMAX": "https://bioneural-portal.vercel.app/entomax.html",
    "HUMIMAX": "https://bioneural-portal.vercel.app/humimax.html"
}

output_dir = "c:/Users/Usuario/Downloads/bioneural-portal-final/qrs_etiquetas"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for name, url in products.items():
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=1,  # Canva users often prefer putting it inside their own white box
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="transparent") # Transparent background looks more professional
    img = img.convert("RGBA")
    
    # Save the QR
    img.save(os.path.join(output_dir, f"QR_{name}.png"))

print("QR codes generated successfully in 'qrs_etiquetas' folder!")
