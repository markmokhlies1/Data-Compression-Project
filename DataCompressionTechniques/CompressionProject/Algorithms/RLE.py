class RLE:
    """Run-Length Encoding for text strings."""

    def compress(self, text: str) -> str:
        if not text:
            return ""
        out = []
        count = 1
        for i in range(1, len(text)):
            if text[i] == text[i - 1]:
                count += 1
            else:
                out.append(f"{count}{text[i-1]}")
                count = 1
        out.append(f"{count}{text[-1]}")
        return "".join(out)

    def decompress(self, encoded: str) -> str:
        if not encoded:
            return ""
        out = []
        num = ""
        for ch in encoded:
            if ch.isdigit():
                num += ch
            else:
                out.append(ch * int(num))
                num = ""
        return "".join(out)



