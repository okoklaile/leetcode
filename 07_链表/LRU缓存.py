class Node:
    def __init__(self,key=0,val=0,next=None,prev=None):
        self.key=key
        self.val=val
        self.next=next
        self.prev=prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.mp={}
        self.head_key
    def get(self, key: int) -> int:
        

    def put(self, key: int, value: int) -> None:
        if key in mp:
            mp[key].key=key
            mp[key].val=value
        else:
            if not mp:
                mp[key]=Node(key,value)
                self.head_key=key
                



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)