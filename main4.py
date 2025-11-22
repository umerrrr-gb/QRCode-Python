import qrcode
from qrcode import ERROR_CORRECT_L, constants

qr = qrcode.QRCode(
  version=1,
  error_correction = qrcode.constants.ERROR_CORRECT_L,
  box_size=10
  border=4
)
qr.add_data("https://www.youtube.com/watch?v=ix9cRaBkVe0")

img = qr.make_image()
img.save("qrcode.jpg")