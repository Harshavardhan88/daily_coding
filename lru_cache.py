# lru cache - keeps only the most recently used items,
# throws out the least recently used one when it gets full
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        # -1 means the key is not in the cache
        if key not in self.cache:
            return -1
        # mark it as just used by moving it to the end
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        # cache is full, drop the item we used longest ago
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def show(self):
        # oldest (least recently used) first
        return list(self.cache.items())


cache = LRUCache(3)

cache.put(1, "one")
cache.put(2, "two")
cache.put(3, "three")
print(cache.show())

print(cache.get(1))  # 1 was just used, so it stays
print(cache.show())

cache.put(4, "four")  # cache is full, 2 is the least recently used
print(cache.show())

print(cache.get(2))  # -1, it was thrown out
print(cache.get(4))

cache.put(3, "THREE")  # updating a key also counts as using it
print(cache.show())

small = LRUCache(1)
small.put("a", 10)
small.put("b", 20)
print(small.show())
print(small.get("a"))
