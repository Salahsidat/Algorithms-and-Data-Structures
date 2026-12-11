"""Basic data structures implemented without library containers for their core logic."""

class Array:
    def __init__(self):
        self._data = [None] * 4
        self._size = 0

    def __len__(self):
        return self._size

    def _check(self, index):
        if not 0 <= index < self._size:
            raise IndexError(index)

    def __getitem__(self, index):
        self._check(index)
        return self._data[index]

    def __setitem__(self, index, value):
        self._check(index)
        self._data[index] = value

    def append(self, value):
        self.insert(self._size, value)

    def insert(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError(index)
        if self._size == len(self._data):
            new = [None] * (2 * len(self._data))
            for i in range(self._size):
                new[i] = self._data[i]
            self._data = new
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def pop(self, index=None):
        if index is None:
            index = self._size - 1
        value = self[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._size -= 1
        self._data[self._size] = None
        return value

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


class LinkedList:
    def __init__(self):
        self.head = self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def append(self, value):
        node = Node(value)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def appendleft(self, value):
        node = Node(value)
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node
        self._size += 1

    def _unlink(self, node):
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
        self._size -= 1
        return node.value

    def remove(self, value):
        node = self.head
        while node is not None:
            if node.value == value:
                self._unlink(node)
                return
            node = node.next
        raise ValueError(value)

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next


class Deque(LinkedList):
    def pop(self):
        if self.tail is None:
            raise IndexError('empty deque')
        return self._unlink(self.tail)

    def popleft(self):
        if self.head is None:
            raise IndexError('empty deque')
        return self._unlink(self.head)


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    @staticmethod
    def height(node):
        return node.height if node else 0

    def _update(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def _balance(self, node):
        return self.height(node.left) - self.height(node.right)

    def _left(self, node):
        top = node.right
        node.right = top.left
        top.left = node
        self._update(node)
        self._update(top)
        return top

    def _right(self, node):
        top = node.left
        node.left = top.right
        top.right = node
        self._update(node)
        self._update(top)
        return top

    def _rebalance(self, node):
        self._update(node)
        if self._balance(node) > 1:
            if self._balance(node.left) < 0:
                node.left = self._left(node.left)
            return self._right(node)
        if self._balance(node) < -1:
            if self._balance(node.right) > 0:
                node.right = self._right(node.right)
            return self._left(node)
        return node

    def insert(self, key):
        def add(node):
            if node is None:
                return AVLNode(key)
            if key < node.key:
                node.left = add(node.left)
            elif key > node.key:
                node.right = add(node.right)
            else:
                return node
            return self._rebalance(node)
        self.root = add(self.root)

    def delete(self, key):
        def remove(node, key):
            if node is None:
                return None
            if key < node.key:
                node.left = remove(node.left, key)
            elif key > node.key:
                node.right = remove(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = node.right
                while successor.left:
                    successor = successor.left
                node.key = successor.key
                node.right = remove(node.right, successor.key)
            return self._rebalance(node)
        self.root = remove(self.root, key)

    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def inorder(self):
        def walk(node):
            if node:
                yield from walk(node.left)
                yield node.key
                yield from walk(node.right)
        return list(walk(self.root))
