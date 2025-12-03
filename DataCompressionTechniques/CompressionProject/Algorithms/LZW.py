
class LZW:
    """Simple LZW encoding/decoding on text. Outputs a string of integers separated by spaces."""

    def compress(self, text: str) -> str:
        if not text:
            return ""
        dict_size = 256
        dictionary = {chr(i): i for i in range(dict_size)}
        w = ""
        result = []
        for c in text:
            wc = w + c
            if wc in dictionary:
                w = wc
            else:
                result.append(dictionary[w])
                dictionary[wc] = dict_size
                dict_size += 1
                w = c
        if w:
            result.append(dictionary[w])
        return " ".join(map(str, result))

    def decompress(self, code_str: str) -> str:
        if not code_str.strip():
            return ""
        codes = list(map(int, code_str.strip().split()))
        dict_size = 256
        dictionary = {i: chr(i) for i in range(dict_size)}
        w = chr(codes[0])
        result = [w]
        for k in codes[1:]:
            if k in dictionary:
                entry = dictionary[k]
            elif k == dict_size:
                entry = w + w[0]
            else:
                raise ValueError("Bad compressed k: %s" % k)
            result.append(entry)
            dictionary[dict_size] = w + entry[0]
            dict_size += 1
            w = entry
        return "".join(result)




