class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1

        self.update(self.map[key])
        return self.map[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            n = self.map[key]
            n.val = value
            self.update(n)
        else:
            n = Node(key, value)

            if len(self.map) == self.capacity:
                lastNode = self.tail.prev
                self.delete(lastNode)
                del self.map[lastNode.key]

            self.map[key] = n
            self.add(n)

    def update(self, n):
        self.delete(n)
        self.add(n)

    def delete(self, n):
        preNode = n.prev
        nextNode = n.next
        preNode.next = nextNode
        nextNode.prev = preNode

    def add(self, n):
        nextNode = self.head.next
        self.head.next = n
        n.prev = self.head
        n.next = nextNode
        nextNode.prev = n
