from PIL import Image

def quantize_image(path):
    img = Image.open(path)
    quantized = img.quantize(kmeans=4)
    quantized.show()

