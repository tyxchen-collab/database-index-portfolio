"""Independent educational demonstration; not the original course database."""
from collections import defaultdict
from threading import Lock

class IndexDemo:
    def __init__(self):
        self._records = {}
        self._buckets = defaultdict(set)
        self._lock = Lock()

    def put(self, rid: int, value: int):
        with self._lock:
            if rid in self._records:
                old = self._records[rid]
                self._buckets[old].remove(rid)
                if not self._buckets[old]:
                    del self._buckets[old]
            self._records[rid] = value
            self._buckets[value].add(rid)

    def delete(self, rid: int):
        with self._lock:
            value = self._records.pop(rid)
            self._buckets[value].remove(rid)
            if not self._buckets[value]:
                del self._buckets[value]

    def lookup(self, value: int):
        with self._lock:
            return sorted(self._buckets.get(value, ()))

    def range_lookup(self, low: int, high: int):
        with self._lock:
            return [rid for value in sorted(self._buckets)
                    if low <= value <= high
                    for rid in sorted(self._buckets[value])]

    def snapshot(self):
        with self._lock:
            return dict(self._records), {v: sorted(ids) for v, ids in self._buckets.items()}

if __name__ == "__main__":
    demo = IndexDemo()
    for rid, value in [(1, 100), (2, 200), (3, 100)]:
        demo.put(rid, value)
    print("Exact lookup:", demo.lookup(100))
    print("Range lookup:", demo.range_lookup(100, 200))
    demo.put(1, 300)
    print("After update:", demo.snapshot())
