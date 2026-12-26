class Queue:
    def __init__(self):
        self._items = [None] * 4
        self._front = 0
        self._size = 0

    def _grow(self):
        new_items = [None] * (len(self._items) * 2)
        for i in range(self._size):
            index = (self._front + i) % len(self._items)
            new_items[i] = self._items[index]
        self._items = new_items
        self._front = 0

    def enqueue(self, value):
        if self._size == len(self._items):
            self._grow()
        rear = (self._front + self._size) % len(self._items)
        self._items[rear] = value
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Kuyruk boş, eleman çıkarılamaz.")
        value = self._items[self._front]
        self._items[self._front] = None
        self._front = (self._front + 1) % len(self._items)
        self._size -= 1
        return value
    def peek(self):
if self.is_empty():
            raise IndexError("Kuyruk boş.")
        return self._items[self._front]

    def search(self, value):
        for i in range(self._size):
            index = (self._front + i) % len(self._items)
            if self._items[index] == value:
                return True
        return False

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def display(self):
        values = []
        for i in range(self._size):
            index = (self._front + i) % len(self._items)
            values.append(str(self._items[index]))
        return " → ".join(values) or "(boş)"


if __name__ == "__main__":
    queue = Queue()
    print("=== QUEUE / KUYRUK ===")

    for name in ["Ali", "Zeynep", "Ece"]:
        queue.enqueue(name)

    print("Kuyruk (ön → arka):", queue.display())
    print("İlk eleman:", queue.peek())
    print("Zeynep aranıyor:", queue.search("Zeynep"))
    print("Servis alan kişi:", queue.dequeue())
    queue.enqueue("Deniz")
    print("Güncel kuyruk:", queue.display())
    print("Eleman sayısı:", queue.size())

    queue.enqueue("Mert")
    queue.enqueue("Elif")
    assert queue.size() == 5
    assert queue.search("Elif")
    assert queue.dequeue() == "Zeynep"
    assert queue.dequeue() == "Ece"
    assert queue.dequeue() == "Deniz"
    assert queue.dequeue() == "Mert"
    assert queue.dequeue() == "Elif"
    assert queue.is_empty()
    try:
        queue.dequeue()
    except IndexError as error:
        print("Boş kuyruk kontrolü:", error)
    else:
        raise AssertionError("Boş kuyrukta hata bekleniyordu.")