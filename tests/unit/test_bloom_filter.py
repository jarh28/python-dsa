import pytest

from src.bloom_filter import BloomFilter


@pytest.mark.parametrize("indexes", [[100, 200, 300], [0, 512, 1023, 345]])
def test_insert(monkeypatch: pytest.MonkeyPatch, indexes: list[int]):
    k = len(indexes)
    monkeypatch.setattr(BloomFilter, "_hash", lambda self, key: indexes)
    bf = BloomFilter(k, 1024)
    bf.insert("1")
    assert all(bf._get(index) for index in indexes)


@pytest.mark.parametrize("indexes", [[100, 200, 300], [0, 512, 1023, 345]])
def test_lookup(monkeypatch: pytest.MonkeyPatch, indexes: list[int]):
    k = len(indexes)
    monkeypatch.setattr(BloomFilter, "_hash", lambda self, key: indexes)
    bf = BloomFilter(k, 1024)
    for index in indexes:
        bf._set(index)
    assert bf.lookup("1")


@pytest.mark.parametrize("k, size", [(3, 1024), (512, 128), (1, 1)])
def test_hash(k: int, size: int):
    bf = BloomFilter(k, size)
    indexes = list(bf._hash("1"))
    assert len(indexes) == k
    assert all(0 <= index < size for index in indexes)


@pytest.mark.parametrize(
    "k, size", [(0, 1024), (3, 0), (0, 0), (-5, 100), (3, -4), (-1, -1)]
)
def test_invalid_instanciation(k, size):
    with pytest.raises(ValueError):
        BloomFilter(k, size)


@pytest.fixture(autouse=True)
def inserted_keys():
    return [f"key-{i}" for i in range(10_000)]


@pytest.fixture(autouse=True)
def unknown_keys():
    return [f"unknown-{i}" for i in range(100_000)]


@pytest.mark.parametrize("k, size", [(7, 100_000), (3, 1024)])
def test_no_false_negatives(inserted_keys, k, size):
    bf = BloomFilter(k, size)
    for key in inserted_keys:
        bf.insert(key)
    assert all(bf.lookup(key) for key in inserted_keys)


@pytest.mark.parametrize("k, size", [(7, 100_000), (3, 1024)])
def test_false_positive_rate(inserted_keys, unknown_keys, k, size):
    bf = BloomFilter(k, size)
    expteced_false_positive_rate = (1 - (1 - 1 / size) ** (len(inserted_keys) * k)) ** k
    for key in inserted_keys:
        bf.insert(key)
    false_positives = sum(bf.lookup(key) for key in unknown_keys)
    rate = false_positives / len(unknown_keys)
    assert rate <= expteced_false_positive_rate + expteced_false_positive_rate * 0.01, (
        f"false positive rate: {rate:.4%}, expected rate: {expteced_false_positive_rate:.4%}"
    )
