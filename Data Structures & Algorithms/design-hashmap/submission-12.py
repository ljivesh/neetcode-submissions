class MyHashMapNode:

    def __init__(self, key: int, value: int):
        self.root = self
        self.val = (key, value)
        self.next = None

    def __getitem__(self, key: int):
        
        current = self.root

        while current is not None:
            if current.val[0] == key:
                return current.val[1]

            current = current.next

        return -1

    def __setitem__(self, key: int, value: int):

        if self.root == None:
            self.val = (key, value)
            self.root = self
            self.next = None 
            return

        current = self.root
     
        while current.next is not None:
            if current.val[0] == key:
                current.val = (key, value)
                return 
            current = current.next

        if current.val[0] == key:
            current.val = (key, value)
            return

        current.next = MyHashMapNode(key, value)

    def __delitem__(self, key: int):

        current = self.root

        if current is None:
            return

        if current.val[0] == key:
            self.root = current.next 
            return

        while current.next is not None:
            if current.next.val[0] == key:    
                next = current.next
                
                current.next = next.next
                return
            current = current.next

                
    def __iter__(self):
        current = self.root

        while current is not None:
            yield current.val

            current = current.next 

class MyHashMap:

    def __init__(self):
        self.size = 0
        self.initialSize = 769
        self.map = [None for i in range(self.initialSize)]
        
    def __hash(self, key):
        return key % len(self.map)

    def put(self, key: int, value: int) -> None:
        hash = self.__hash(key)
        if self.map[hash] is not None:
            self.map[hash][key] = value
            return
        
        self.map[hash] = MyHashMapNode(key, value)

    def get(self, key: int) -> int:
        hash = self.__hash(key)
        if self.map[hash] is not None:
            return self.map[hash][key]

        return -1

    def remove(self, key: int) -> None:
        hash = self.__hash(key)
        if self.map[hash] is not None:
            del self.map[hash][key] 
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)