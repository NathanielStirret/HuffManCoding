import heapq
from collections import Counter

class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(freqs):
    heap = [Node(ch, fr) for ch, fr in freqs.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)

        merged = Node(None, a.freq + b.freq, a, b)
        heapq.heappush(heap, merged)

    return heap[0]


def make_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}

    if node.char is not None:
        codes[node.char] = prefix
        return codes


    make_codes(node.left, prefix + "0", codes)
    make_codes(node.right, prefix + "1", codes)

    return codes


#user input
text = input("Enter a string to encode: ")

# Count character frequencies
freqs = Counter(text)

# Build Huffman tree
tree = build_huffman_tree(freqs)

# Generate codes
codes = make_codes(tree)

print("\nHuffman Codes:")
for ch, code in codes.items():
    print(f"'{ch}': {code}")
