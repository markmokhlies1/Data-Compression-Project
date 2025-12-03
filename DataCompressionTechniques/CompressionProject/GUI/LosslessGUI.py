import tkinter as tk
from tkinter import filedialog, messagebox

from Algorithms.RLE import RLE
from Algorithms.Huffman import Huffman
from Algorithms.Golomb import Golomb
from Algorithms.LZW import LZW
from Utils.FileManager import FileManager

class LosslessGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Lossless Compression")
        self.window.geometry("400x300")

        tk.Label(self.window, text="Select Lossless Technique", font=("Arial", 14)).pack(pady=20)

        tk.Button(self.window, text="RLE", width=20, command=lambda: self.select_file("rle")).pack(pady=5)
        tk.Button(self.window, text="Huffman", width=20, command=lambda: self.select_file("huffman")).pack(pady=5)
        tk.Button(self.window, text="Golomb", width=20, command=lambda: self.select_file("golomb")).pack(pady=5)
        tk.Button(self.window, text="LZW", width=20, command=lambda: self.select_file("lzw")).pack(pady=5)

        self.window.mainloop()

    def select_file(self, method):
        filepath = filedialog.askopenfilename()

        if not filepath:
            return

        fm = FileManager()

        data = fm.read_text(filepath)

        if method == "rle":
            algo = RLE()
            compressed = algo.compress(data)
        elif method == "huffman":
            algo = Huffman()
            compressed = algo.compress(data)
        elif method == "golomb":
            algo = Golomb()
            compressed = algo.compress(data)
        else:
            algo = LZW()
            compressed = algo.compress(data)

        save_path = filedialog.asksaveasfilename(defaultextension=".txt")
        fm.write_text(save_path, compressed)

        messagebox.showinfo("Done", f"{method.upper()} Compression Applied Successfully!")







