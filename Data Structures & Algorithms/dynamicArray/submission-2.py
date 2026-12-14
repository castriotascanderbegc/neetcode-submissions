class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity   = capacity
        self.length     = 0
        self.arr        = [None] * self.capacity

    # Get the value at i-th index
    def get(self, i: int) -> int:
        # assume index i to be i >= 0 and i < length of the array
        return self.arr[i]

    # Set the value at i-th index with elem n
    def set(self, i: int, n: int) -> None:
        # assume index i to be i >= 0 and i < length of the array
        self.arr[i] = n

    # Insert n in the last position of the array
    def pushback(self, n: int) -> None:
        # if length == capacity, then resize
        if self.length == self.capacity:
            # resize the array by doubling the capacity
            self.resize()
        # insert n at next empty position
        self.arr[self.length] = n
        self.length += 1

    # Remove and return last element in the array
    def popback(self) -> int:
        # assume array is non-empty
        toReturn = self.arr[self.length - 1]
        self.length -=1
        return toReturn
 
    # Resize capacity of the array once reached full capacity
    def resize(self) -> None:
        self.capacity *= 2
        newArray = [0] * self.capacity
        for i in range(self.length):
            newArray[i] = self.arr[i]
        self.arr = newArray
    
    # Return number of elements in the array
    def getSize(self) -> int:
        return self.length
    
    # Return size of the array
    def getCapacity(self) -> int:
        return self.capacity
