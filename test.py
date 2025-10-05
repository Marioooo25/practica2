import qrcode
img = qrcode.make('https://www.youtube.com/watch?v=HOEC-eh_JZw')
type(img)  # qrcode.image.pil.PilImage
img.save("some_file.png")