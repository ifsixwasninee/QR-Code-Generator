#Imports QR Code generations Libraries & capabilities.
import qrcode

def generate_qr_code(text, file_name):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#6aff9b", back_color="white")
    img.save(file_name)

#Input text to generrate QR Code for...
text = "hhtps://b001.io"

# File name to save the newly generated QR Code image.
file_name = "qr_code.png"

#Funtion to generate the QR Code.
generate_qr_code(text, file_name)
print(f"QR Code successfully saved & generated as {file_name}")