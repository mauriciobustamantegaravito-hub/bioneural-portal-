import qrcode
import os

url = "https://bioneural-portal.vercel.app/"
output_dir = "c:/Users/Usuario/Downloads/bioneural-portal-final/qrs_etiquetas"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=1,
)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="transparent")
img = img.convert("RGBA")

img.save(os.path.join(output_dir, "QR_INICIO.png"))
print("Done")
