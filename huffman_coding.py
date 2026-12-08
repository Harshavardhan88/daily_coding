# huffman coding - builds prefix codes from character frequencies,
# so common characters get short codes and rare ones get longer ones
import heapq


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # heapq needs this to compare nodes with equal frequency
    def __lt__(self, other):
        return self.freq < other.freq


def build_tree(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1

    heap = []
    for ch, count in freq.items():
        heapq.heappush(heap, Node(ch, count))

    # single unique character - give it the code "0"
    if len(heap) == 1:
        only = heapq.heappop(heap)
        root = Node(None, only.freq)
        root.left = only
        return root

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        merged = Node(None, first.freq + second.freq)
        merged.left = first
        merged.right = second
        heapq.heappush(heap, merged)

    return heap[0]


def make_codes(node, code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = code
        return
    make_codes(node.left, code + "0", codes)
    make_codes(node.right, code + "1", codes)


def huffman_codes(text):
    if not text:
        return {}
    root = build_tree(text)
    codes = {}
    make_codes(root, "", codes)
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, root):
    result = []
    node = root
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)


text = "aaabbc"
root = build_tree(text)
codes = {}
make_codes(root, "", codes)
print(codes)

bits = encode(text, codes)
print(bits)
print(decode(bits, root))

longer = "hello huffman"
root = build_tree(longer)
codes = {}
make_codes(root, "", codes)
print(codes)
bits = encode(longer, codes)
print(bits, len(bits), "bits vs", len(longer) * 8, "bits raw")
print(decode(bits, root))

print(huffman_codes("aaaa"))
print(huffman_codes(""))
