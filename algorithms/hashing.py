from .structures import Deque


def simple_hash(key, capacity):
    if capacity <= 0:
        raise ValueError('capacity must be positive')
    if isinstance(key, int):
        return key % capacity
    if not isinstance(key, str):
        raise TypeError('use integer or string keys')
    value = 0
    for char in key:
        value = (31 * value + ord(char)) % capacity
    return value


class HashTable:
    def __init__(self, capacity=8):
        if capacity <= 0:
            raise ValueError('capacity must be positive')
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[simple_hash(key, len(self._buckets))]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > len(self._buckets) * 0.75:
            old = self._buckets
            self._buckets = [[] for _ in range(len(old) * 2)]
            for chain in old:
                for k, v in chain:
                    self._bucket(k).append((k, v))

    def get(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
        raise KeyError(key)

    def delete(self, key):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError('capacity must be positive')
        self.capacity = capacity
        self._nodes = HashTable()
        self._order = Deque()

    def __len__(self):
        return len(self._nodes)

    def _touch(self, node):
        pair = self._order._unlink(node)
        self._order.append(pair)
        self._nodes.put(pair[0], self._order.tail)

    def get(self, key):
        node = self._nodes.get(key)
        value = node.value[1]
        self._touch(node)
        return value

    def put(self, key, value):
        try:
            node = self._nodes.get(key)
        except KeyError:
            node = None
        if node is not None:
            node.value = (key, value)
            self._touch(node)
            return
        if len(self) == self.capacity:
            old_key, _ = self._order.popleft()
            self._nodes.delete(old_key)
        self._order.append((key, value))
        self._nodes.put(key, self._order.tail)
