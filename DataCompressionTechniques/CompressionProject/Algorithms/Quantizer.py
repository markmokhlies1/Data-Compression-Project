from PIL import Image
import os

class Quantizer:

    def quantize_file(self, input_path: str, output_path: str = None, k: int = 16, show: bool = False):
        img = Image.open(input_path).convert("RGB")

        quant = img.quantize(colors=k, method=Image.MEDIANCUT)
        if output_path is None:
            base, ext = os.path.splitext(input_path)
            output_path = f"{base}_quant_{k}.png"
        quant.save(output_path)
        if show:
            quant.show()
        return output_path




