class HashMap:
    def __init__(self, capacity=8):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Kapasite pozitif bir tam sayı olmalıdır.")
        self.capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _hash(self, key):
        if not isinstance(key, str):
            raise TypeError("Anahtar metin türünde olmalıdır.")

        result = 0
        for char in key:
            result = (result * 31 + ord(char)) % self.capacity
        return result

    def put(self, key, value):
        bucket = self._buckets[self._hash(key)]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i][1] = value  
                return

        bucket.append([key, value])
        self._size += 1

    def get(self, key):
        bucket = self._buckets[self._hash(key)]
        for stored_key, stored_value in bucket:
            if stored_key == key:
                return stored_value
        return None
def search(self, key):
        bucket = self._buckets[self._hash(key)]
        for stored_key, _ in bucket:
            if stored_key == key:
                return True
        return False

    def delete(self, key):
        bucket = self._buckets[self._hash(key)]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def display(self):
        lines = []
        for i, bucket in enumerate(self._buckets):
            if bucket:
                pairs = [f"{key}: {value}" for key, value in bucket]
                lines.append(f"[{i}] " + " | ".join(pairs))
        return "\n".join(lines) or "(boş)"


if __name__ == "__main__":
    hashmap = HashMap()
    print("=== HASHMAP / HASH TABLOSU ===")

hashmap.put("matematik", 85)
    hashmap.put("fizik", 90)
    hashmap.put("yazilim", 95)
    print("Ders notları:")
    print(hashmap.display())
    print("Fizik notu:", hashmap.get("fizik"))

    hashmap.put("matematik", 92)
    print("Güncellenen matematik notu:", hashmap.get("matematik"))
    print("Yazılım bulundu mu?", hashmap.search("yazilim"))
    print("Fizik silindi mi?", hashmap.delete("fizik"))
    print("Eleman sayısı:", hashmap.size())

    collision_map = HashMap()
    collision_map.put("a", 100)
    collision_map.put("i", 200)
    assert collision_map._hash("a") == collision_map._hash("i")
    print("Çakışma örneği:")
    print(collision_map.display())
    assert collision_map.get("a") == 100
    assert collision_map.get("i") == 200
    collision_map.put("a", 300)
    assert collision_map.size() == 2
    assert collision_map.delete("a")
    assert collision_map.get("i") == 200
    assert not collision_map.search("a")
    assert collision_map.get("olmayan") is None