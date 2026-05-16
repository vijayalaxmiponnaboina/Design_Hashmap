class MyHashMap:

    def __init__(self):
        hashmap={}

    def put(self, key: int, value: int) -> None:
        if key,value in hashmap:
            value+=1
        else:
            key,value=1

    def get(self, key: int) -> int:
        if key in hashmap:
            return value
        else:
            return -1

    def remove(self, key: int) -> None:
        return hashmap.pop()


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)