import hashlib


class BloomFilter:
    def __init__(self, k: int, size: int):
        if k < 1 or size < 1:
            raise ValueError("`k` and `size` values must be positive numbers")
        self._k = k
        self._size = size
        self._bits: bytearray = bytearray((self._size + 7) // 8)

    def insert(self, key: str):
        indexes = self._hash(key)
        for index in indexes:
            self._set(index)

    def lookup(self, key: str) -> bool:
        indexes = self._hash(key)
        return all(self._get(index) for index in indexes)

    def _hash(self, key: str) -> list[int]:
        digest = hashlib.blake2b(key.encode(), digest_size=16).digest()
        h1 = int.from_bytes(digest[:8], "little")
        h2 = int.from_bytes(digest[8:], "little")
        return [(h1 + i * h2) % self._size for i in range(self._k)]

    def _get(self, index) -> bool:
        byte_index = index // 8
        bit_index = index % 8
        return bool(self._bits[byte_index] & (1 << bit_index))

    def _set(self, index):
        byte_index = index // 8
        bit_index = index % 8
        self._bits[byte_index] |= 1 << bit_index
