import qrcode

data = "https://mjavedali.github.io/generate-qr/"

qr = qrcode.make(data)
qr.save("my_qr_code.png")

print("QR Code generated!")