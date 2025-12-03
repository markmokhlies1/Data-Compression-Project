class FileManager:
    def read_text(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def write_text(self, path, data):
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)



