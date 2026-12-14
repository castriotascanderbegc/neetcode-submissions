class Pair:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value

class HashTable:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.map = [None] * self.capacity


    def insert(self, key: int, value: int) -> None:
        index = self._hash(key)
        while True:
            if self.map[index] == None:
                self.map[index] = Pair(key, value)
                self.size += 1

                if self.size >= self.capacity // 2:
                    self.resize()
                return 
            
            elif self.map[index].key == key:
                self.map[index].value = value
                return

            index +=1
            index = index % self.capacity


    def get(self, key: int) -> int:
        index = self._hash(key)
        while self.map[index] != None:
            if self.map[index].key == key:
                return self.map[index].value
            index += 1
            index = index % self.capacity
        return -1

    def remove(self, key: int) -> bool:

        if self.get(key) == -1:
            return False

        index = self._hash(key)
        while True:

            if self.map[index].key == key:
                self.map[index] = None
                self.size -= 1

                return True

            index += 1
            index = index % self.capacity



    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        self.capacity *= 2

        newMap = [None] * self.capacity

        oldMap = self.map
        self.map = newMap
        self.size = 0
        for pair in oldMap:
            if pair:
                self.insert(pair.key, pair.value)
        
         
    def _hash(self, key) -> int:
        #index = key + ord(str(key))
        return key % self.capacity


