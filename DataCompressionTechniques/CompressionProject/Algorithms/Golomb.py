import math

class Golomb:
    """Simple Golomb coding applied to byte values (0..255).
    We map each byte (ord) to a non-negative integer and encode using parameter m.
    Encoded output is a plain '0'/'1' bitstring. Header stores m.
    """

    def encode_number(self, n: int, m: int) -> str:
        q = n // m
        r = n % m
        
        unary = "0" * q + "1"
        b = math.ceil(math.log2(m))
        cutoff = (1 << b) - m
        if r < cutoff:
            fmt = format(r, f"0{b-1}b")
            return unary + fmt
        else:
            r += cutoff
            fmt = format(r, f"0{b}b")
            return unary + fmt

    def decode_bits(self, bits: str, m: int) -> (list, int):
        i = 0
        res = []
        while i < len(bits):
            q = 0
            while i < len(bits) and bits[i] == "0":
                q += 1
                i += 1
            if i >= len(bits):
                break
            i += 1
            b = math.ceil(math.log2(m))
            cutoff = (1 << b) - m
            if i + (b-1) <= len(bits):
                part = bits[i:i + (b-1)]
                val = int(part, 2) if part else 0
                if val < cutoff:
                    r = val
                    i += (b-1)
                else:
                    if i + b <= len(bits):
                        part2 = bits[i:i + b]
                        r = int(part2, 2) - cutoff
                        i += b
                    else:
                        break
            else:
                break
            n = q * m + r
            res.append(n)
        return res, i

    def compress(self, text: str, m: int = 10) -> str:
        if not text:
            return f"{m}\n"
        vals = [ord(c) for c in text]
        bits = []
        for v in vals:
            bits.append(self.encode_number(v, m))
        return f"{m}\n" + "".join(bits)

    def decompress(self, encoded: str) -> str:
        if not encoded:
            return ""
        header, bits = encoded.split("\n", 1)
        m = int(header)
        nums, _ = self.decode_bits(bits, m)
        return "".join(chr(n) for n in nums)





