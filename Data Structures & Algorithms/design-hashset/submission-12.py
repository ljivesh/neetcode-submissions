class MyHashSet:

    def __init__(self):
        self.size = 0
        self.pct = 0.2
        self.hash_set = [None for i in range(50)]

    def __grow(self):
        if self.size / len(self.hash_set) > 0.2:
            prev_set = self.hash_set.copy()
            
            self.size = 0
            self.hash_set = [None for i in range(10*len(self.hash_set))]
            for key in prev_set:
                if key is not None and key != -1:
                    self.add(key)


    def __get_hashed_index(self, key: int) -> int:
        return key % len(self.hash_set)

    def add(self, key: int) -> None:
        
        hashed_idx = self.__get_hashed_index(key)

        idx = hashed_idx
        first_pass = True 
        


        while self.hash_set[idx] is not None:
            if self.hash_set[idx] == key:
                return None

            if idx == hashed_idx: 
                if first_pass:
                    first_pass = False
                else:
                    return None

            idx = (idx+1)% len(self.hash_set)


        self.hash_set[idx] = key
        self.size += 1  
        self.__grow()

    def remove(self, key: int) -> None:
        hashed_idx = self.__get_hashed_index(key)
        idx = hashed_idx
        first_pass = True 
        while self.hash_set[idx] != key:
            if idx == hashed_idx:
                if first_pass:
                    first_pass = False
                else:
                    return None

            if self.hash_set[idx] is None:
                return None        
            idx = (idx + 1)% len(self.hash_set)

        self.hash_set[idx] = -1
            
        return None
        
    def contains(self, key: int) -> bool:

        hashed_idx = self.__get_hashed_index(key)

        idx = hashed_idx
        first_pass = True 
        while self.hash_set[idx] != key:
            if idx == hashed_idx: 
                if first_pass:
                    first_pass = False
                else:
                    # print("CONTAINS: ", idx, self.hash_set[idx], key)

                    return False
                

            if self.hash_set[idx] is None:
                return False

            idx = (idx + 1)% len(self.hash_set)
           


        return True

            


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)