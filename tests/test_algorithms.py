import random
import unittest
from algorithms.structures import Array, LinkedList, Deque, AVLTree
from algorithms.sorting import bubble_sort, quick_sort
from algorithms.hashing import simple_hash, HashTable, LRUCache


class Tests(unittest.TestCase):
    def test_array(self):
        a = Array()
        for i in range(20): a.append(i)
        a.insert(2, 99)
        self.assertEqual(a.pop(2), 99)
        a[0] = 100
        self.assertEqual(list(a), [100] + list(range(1, 20)))
        self.assertEqual(a.pop(), 19)
        with self.assertRaises(IndexError): a[100]

    def test_array_empty(self):
        with self.assertRaises(IndexError): Array().pop()

    def test_list(self):
        a = LinkedList()
        a.append(2); a.appendleft(1); a.append(3)
        a.remove(2); a.remove(1); a.remove(3)
        self.assertEqual(list(a), [])
        self.assertIsNone(a.tail)
        with self.assertRaises(ValueError): a.remove(4)

    def test_deque(self):
        d = Deque()
        d.append(2); d.appendleft(1); d.append(3)
        self.assertEqual(d.pop(), 3)
        self.assertEqual(d.popleft(), 1)
        self.assertEqual(d.pop(), 2)
        for method in (d.pop, d.popleft):
            with self.assertRaises(IndexError): method()

    def check_avl(self, node):
        if node is None: return 0
        left = self.check_avl(node.left)
        right = self.check_avl(node.right)
        self.assertLessEqual(abs(left-right), 1)
        self.assertEqual(node.height, 1 + max(left, right))
        return node.height

    def test_avl_rotations(self):
        for keys in ([3,2,1], [1,2,3], [3,1,2], [1,3,2]):
            t = AVLTree()
            for k in keys: t.insert(k)
            self.assertEqual(t.root.key, 2)
            self.assertEqual(t.inorder(), [1,2,3])
            self.check_avl(t.root)

    def test_avl_random(self):
        t = AVLTree(); keys = list(range(100)); random.Random(42).shuffle(keys)
        remaining = set()
        for k in keys:
            t.insert(k); remaining.add(k); self.check_avl(t.root)
        t.insert(keys[0]); self.assertEqual(t.inorder(), sorted(remaining))
        for k in keys:
            self.assertTrue(t.search(k)); t.delete(k); remaining.remove(k)
            self.assertFalse(t.search(k)); self.check_avl(t.root)
            self.assertEqual(t.inorder(), sorted(remaining))
        t.delete(999)

    def test_sorting(self):
        rng = random.Random(42)
        for sort in (bubble_sort, quick_sort):
            for values in ([], [1], [2,1], [3,3,3], list(range(30)), list(range(30,-1,-1)), [rng.randrange(-10,11) for _ in range(100)]):
                original = values[:]
                self.assertEqual(sort(values), sorted(values))
                self.assertEqual(values, original)

    def test_quick_large(self):
        self.assertEqual(quick_sort([1]*5000), [1]*5000)

    def test_hash(self):
        self.assertEqual(simple_hash(9,8), 1)
        self.assertEqual(simple_hash('abc',8), simple_hash('abc',8))
        with self.assertRaises(ValueError): simple_hash('a',0)
        with self.assertRaises(TypeError): simple_hash([],8)

    def test_table(self):
        t = HashTable(4)
        t.put(1,'a'); t.put(5,'b')
        self.assertEqual(t.get(1),'a'); self.assertEqual(t.get(5),'b')
        for i in range(20): t.put(i,i)
        for i in range(20): self.assertEqual(t.get(i),i)
        t.put('key',None); self.assertIsNone(t.get('key'))
        t.delete(5); self.assertEqual(len(t),20)
        with self.assertRaises(KeyError): t.get(5)
        with self.assertRaises(KeyError): t.delete(5)

    def test_lru(self):
        c = LRUCache(2)
        c.put('a',1); c.put('b',2); self.assertEqual(c.get('a'),1)
        c.put('c',3)
        with self.assertRaises(KeyError): c.get('b')
        c.put('a',9); c.put('d',4)
        with self.assertRaises(KeyError): c.get('c')
        self.assertEqual(c.get('a'),9); self.assertEqual(len(c),2)

    def test_lru_single(self):
        c = LRUCache(1); c.put(1,None); self.assertIsNone(c.get(1)); c.put(2,2)
        with self.assertRaises(KeyError): c.get(1)
        with self.assertRaises(ValueError): LRUCache(0)

if __name__ == '__main__': unittest.main()
