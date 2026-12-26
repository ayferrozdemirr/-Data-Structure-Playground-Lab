class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Yığın boş, eleman çıkarılamaz.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Yığın boş.")
        return self._items[-1]

    def search(self, value):
        for item in self._items:
            if item == value:
                return True
        return False

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def display(self):
        return " | ".join(str(item) for item in self._items) or "(boş)"


if __name__ == "__main__":
    stack = Stack()
    print("=== STACK / YIĞIN ===")

    for number in [10, 20, 30]:
        stack.push(number)

    print("Yığın (taban → tepe):", stack.display())
    print("Tepedeki eleman:", stack.peek())
    print("20 aranıyor:", stack.search(20))
    print("99 aranıyor:", stack.search(99))
    print("Çıkarılan eleman:", stack.pop())
    print("Güncel yığın:", stack.display())
    print("Eleman sayısı:", stack.size())

    assert stack.peek() == 20
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert stack.is_empty()
    try:
        stack.pop()
    except IndexError as error:
        print("Boş yığın kontrolü:", error)
    else:
        raise AssertionError("Boş yığında hata bekleniyordu.")
