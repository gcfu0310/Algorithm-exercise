class Node:
    def __init__(self,key=None,val=None,pre=None,next=None):
        self.key=key
        self.val=val
        self.pre=pre
        self.next=next

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dict=dict()
        self.head=Node()
        self.tail=Node()

        self.head.next=self.tail
        self.tail.pre=self.head

    def get(self,key)->int:
        if key in self.dict:
            node=self.dict[key]
            # 删除该节点
            node.pre.next=node.next
            node.next.pre=node.pre

            # 将节点添加到末尾,在链表后面代表最近使用
            self.tail.pre.next=node
            node.pre=self.tail.pre
            node.next=self.tail
            self.tail.pre=node
            return node.val
        else:
            return -1

    def put(self,key:int,value:int)->None:
        if len(self.dict)<self.capacity and key not in self.dict:
            node=Node(key,value,self.tail.pre,self.tail)
            self.tail.pre.next=node
            self.tail.pre=node
            self.dict[key]=node
        elif key in self.dict:
            node=self.dict[key]
            node.val=value

            # 删除该节点
            node.pre.next=node.next
            node.next.pre=node.pre

            # 将该节点添加到链表最后
            self.tail.pre.next=node
            node.pre=self.tail.pre
            node.next=self.tail
            self.tail.pre=node

            # put进来已经超过了容量且key存在，删除最久未使用的节点
        else:
            # 在链表和哈希表中删除最久未使用的节点
            node=self.head.next
            old_key=node.key
            # 在哈希表中删除这个节点
            self.dict.pop(old_key)
            # 在链表中删除这个节点
            node.pre.next=node.next
            node.next.pre=node.pre

            # 往链表和哈希表中添加新节点
            node=Node(key,value,self.tail.pre,self.tail)
            self.tail.pre.next=node
            self.tail.pre=node
            self.dict[key]=node




            
            