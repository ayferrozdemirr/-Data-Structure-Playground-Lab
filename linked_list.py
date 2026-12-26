class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def insert(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def delete(self, value):
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
               if current is self.tail:
                    self.tail = previous

                self._size -= 1
                return True

            previous = current
            current = current.next

        return False

    def search(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def display(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.value))
            current = current.next
        return " → ".join(values + ["None"])

if __name__ == "__main__":
    linked_list = LinkedList()
    print("=== LINKED LIST / BAĞLI LİSTE ===")

    for number in [10, 20, 30, 40]:
        linked_list.insert(number)

    print("Bağlı liste:", linked_list.display())
    print("30 aranıyor:", linked_list.search(30))
    print("20 silindi mi?", linked_list.delete(20))
    print("99 silindi mi?", linked_list.delete(99))
    print("Güncel liste:", linked_list.display())
    print("Eleman sayısı:", linked_list.size())

    assert linked_list.delete(10)  
    assert linked_list.delete(40)  
    assert linked_list.delete(30)  
    assert linked_list.is_empty()
    assert linked_list.tail is None

    linked_list.insert(50)
    assert linked_list.search(50)
    assert linked_list.size() == 1
