class DynamicArray:
    
    def __init__(self, capacity: int):
        self.a  = [None] * capacity

    def get(self, i: int) -> int:
        return self.a[i]

    def set(self, i: int, n: int) -> None:
        self.a[i] = n

    def resize(self) -> None:
        new = [None]*( len(self.a) *2)
        new[:len(self.a)] = self.a[::]
        self.a = new
    def __init__(self, capacity: int):
        self.a = [None] * capacity
        self.size = 0

    def pushback(self, n: int) -> None:
        if self.size == len(self.a):
            self.resize()
        self.a[self.size] = n
        self.size += 1

    def popback(self) -> int:
        self.size -= 1
        return self.a[self.size]

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return len(self.a)