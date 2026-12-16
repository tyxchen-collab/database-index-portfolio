import unittest
from concurrent.futures import ThreadPoolExecutor
from index_demo import IndexDemo

class IndexTests(unittest.TestCase):
    def setUp(self):
        self.index = IndexDemo()
        for rid, value in [(1, 100), (2, 200), (3, 100)]:
            self.index.put(rid, value)

    def test_exact(self):
        self.assertEqual(self.index.lookup(100), [1, 3])
        self.assertEqual(self.index.lookup(999), [])

    def test_range(self):
        self.assertEqual(self.index.range_lookup(100, 200), [1, 3, 2])
        self.assertEqual(self.index.range_lookup(200, 100), [])

    def test_update(self):
        self.index.put(1, 200)
        self.assertEqual(self.index.lookup(100), [3])
        self.assertEqual(self.index.lookup(200), [1, 2])

    def test_delete(self):
        self.index.delete(2)
        self.assertNotIn(200, self.index.snapshot()[1])
        with self.assertRaises(KeyError):
            self.index.delete(2)

    def test_concurrent_writes(self):
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(lambda rid: self.index.put(rid, rid % 7), range(1000)))
        records, buckets = self.index.snapshot()
        self.assertEqual(len(records), 1000)
        self.assertEqual(sum(map(len, buckets.values())), 1000)
        for rid, value in records.items():
            self.assertIn(rid, buckets[value])

if __name__ == "__main__":
    unittest.main()
