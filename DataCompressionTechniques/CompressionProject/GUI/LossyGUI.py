import tkinter as tk
from tkinter import filedialog, messagebox

from Utils import QuantizeImage


class LossyGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Lossy Compression (Quantization)")
        self.window.geometry("400x200")

        tk.Button(self.window, text="Upload Image", width=20,
                  command=self.open_image).pack(pady=40)

        self.window.mainloop()

    def open_image(self):
        path = filedialog.askopenfilename()

        if not path:
            return

        QuantizeImage.quantize_image(path)
        messagebox.showinfo("Done", "Image quantized successfully!")



