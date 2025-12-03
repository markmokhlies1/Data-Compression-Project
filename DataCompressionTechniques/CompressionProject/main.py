import tkinter as tk

from GUI.LosslessGUI import LosslessGUI
from GUI.LossyGUI import LossyGUI


# from GUI.lossless_gui import LosslessGUI
# from GUI.lossy_gui import LossyGUI

class MainMenu:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Data Compression Application")
        self.window.geometry("400x250")

        tk.Label(self.window, text="Choose Compression Type", font=("Arial", 16)).pack(pady=20)

        tk.Button(self.window, text="Lossless Compression", width=25,
                  command=self.open_lossless).pack(pady=10)

        tk.Button(self.window, text="Lossy Compression", width=25,
                  command=self.open_lossy).pack(pady=10)

        self.window.mainloop()

    def open_lossless(self):
        self.window.destroy()
        app = LosslessGUI()

    def open_lossy(self):
        self.window.destroy()
        app = LossyGUI()


if __name__ == "__main__":
    MainMenu()
