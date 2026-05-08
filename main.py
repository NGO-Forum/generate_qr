import qrcode

url = ""

qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data(url)
qr.make(fit=True)

qr_image = qr.make_image(fill_color="black", back_color="white")
qr_image.save("NGOForum.png")

print("QR Code saved as NGOForum_QR.png")
