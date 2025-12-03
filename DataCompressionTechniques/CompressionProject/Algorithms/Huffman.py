import heapq
from collections import Counter, namedtuple

_Node = namedtuple("Node", ["freq", "char", "left", "right"])

class Huffman:
    """Huffman coding for text. Encodes to a string of '0'/'1' for simplicity."""

    def _build_tree(self, text):
        freq = Counter(text)
        heap = []
        for ch, f in freq.items():
            heapq.heappush(heap, (f, _Node(f, ch, None, None)))
        if len(heap) == 1:
            # edge case: single symbol
            f, node = heapq.heappop(heap)
            root = _Node(f, None, node, None)
            return root
        while len(heap) > 1:
            f1, n1 = heapq.heappop(heap)
            f2, n2 = heapq.heappop(heap)
            merged = _Node(f1+f2, None, n1, n2)
            heapq.heappush(heap, (merged.freq, merged))
        return heapq.heappop(heap)[1]

    def _build_codes(self, root):
        codes = {}
        def walk(node, acc=""):
            if node is None:
                return
            if node.char is not None:
                codes[node.char] = acc or "0"  
                return
            walk(node.left, acc + "0")
            walk(node.right, acc + "1")
        walk(root)
        return codes

    def compress(self, text: str) -> str:
        if not text:
            return ""
        root = self._build_tree(text)
        codes = self._build_codes(root)
       
        header_parts = []
        for ch, code in codes.items():
            
            header_parts.append(f"{ord(ch)}:{code}")
        header = "|".join(header_parts)
        bits = "".join(codes[ch] for ch in text)
        return header + "\n" + bits

    def decompress(self, encoded: str) -> str:
        if not encoded:
            return ""
        header, bits = encoded.split("\n", 1)
        parts = header.split("|")
        rev = {}
        for p in parts:
            if not p:
                continue
            ordch, code = p.split(":", 1)
            rev[code] = chr(int(ordch))
       
        out = []
        cur = ""
        for b in bits:
            cur += b
            if cur in rev:
                out.append(rev[cur])
                cur = ""
        return "".join(out)




