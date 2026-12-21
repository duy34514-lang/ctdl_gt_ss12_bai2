"""Câu 2 & Câu 6: Hàng đợi hỗ trợ kỹ thuật cài bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self._size == 0

    def peek(self):
        """Có sẵn."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn."""
        kq = []
        cur = self.head
        while cur is not None:
            kq.append(cur.value)
            cur = cur.next
        return kq

    def enqueue(self, value):
        # HOAN_THIEN (Câu 2a)
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        # HOAN_THIEN (Câu 2b)
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        result = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return result

    def size(self):
        # HOAN_THIEN (Câu 2c)
        return self._size

    def huy_yeu_cau(self, ma):
        # PHA_2 (Câu 6)
        if self.head is None:
            return False

        if self.head.value == ma:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True

        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.value == ma:
                prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next

        return False
