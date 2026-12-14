from algorithms.structures import Array, LinkedList, Deque, AVLTree
from algorithms.sorting import bubble_sort, quick_sort
from algorithms.hashing import HashTable, LRUCache, simple_hash

if __name__ == '__main__':
    a = Array(); a.append(5); a.append(3); print('Array:', list(a))
    linked = LinkedList(); linked.append(2); linked.appendleft(1); print('List:', list(linked))
    d = Deque(); d.append(2); d.appendleft(1); print('Deque:', d.popleft())
    tree = AVLTree()
    for key in [30, 20, 10, 40]: tree.insert(key)
    print('AVL:', tree.inorder())
    print('Bubble:', bubble_sort([5, 2, 3]))
    print('Quick:', quick_sort([5, 2, 3]))
    print('Hash:', simple_hash('abc', 8))
    table = HashTable(); table.put('a', 1); print('Table:', table.get('a'))
    cache = LRUCache(2); cache.put('a', 1); cache.put('b', 2); print('LRU:', cache.get('a'))
print('Bubble Negative:', bubble_sort([3, -1, 3, 0]))
print('Quick Negative:', quick_sort([3, -1, 3, 0]))