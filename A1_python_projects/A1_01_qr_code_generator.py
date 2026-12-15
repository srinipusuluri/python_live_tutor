r"""Python Zero-to-Practice | A1 Python projects | Lesson 01: 01. QR Code Generator

Generate QR codes from URLs or text. The program turns any text into a QR
image you can print or share.

Run:  python A1_01_qr_code_generator.py

Expected output:
    Saved: qr.png
"""

# pip install qrcode pillow
# qrcode is the library that draws QR codes
import qrcode

# A function that turns any text into a QR image file
def make_qr(text, filename="qr.png"):
    qr = qrcode.QRCode(version=None, box_size=10, border=4)  # version=None picks the size automatically
    qr.add_data(text)                                        # the URL or text to encode
    qr.make(fit=True)
    # Draw it as black squares on white
    image = qr.make_image(fill_color="black", back_color="white")
    image.save(filename)                                     # PNG file
    # Give back the file name so we can print it
    return filename

# The text we want people to scan
link = "https://srinipusuluri.github.io/python_live_tutor/"
print("Saved:", make_qr(link))


# Display the saved QR code image (works in Colab / Jupyter; elsewhere just open qr.png)
try:
    from IPython.display import Image, display
    display(Image('qr.png'))
except ImportError:
    print('Open qr.png to see the QR code.')
