import random

from src.bloom_filter import BloomFilter


def test_insert_benchmark(benchmark):
    k, size = 7, 100_000
    keys = [f"key-{random.randrange(size)}" for _ in range(int(size * 0.01) + 1)]

    def insert_random_keys():
        b = BloomFilter(k, size)
        for key in keys:
            b.insert(key)

    benchmark(insert_random_keys)


def test_lookup_benchmark(benchmark):
    k, size = 7, 100_000
    keys = [f"key-{random.randrange(size)}" for _ in range(int(size * 0.01) + 1)]
    b = BloomFilter(k, size)
    split_index = int(len(keys) * 0.2)
    for key in keys[:split_index]:
        b.insert(key)
    random.shuffle(keys)

    def lookup_random_keys():
        for key in keys:
            b.lookup(key)

    benchmark(lookup_random_keys)
