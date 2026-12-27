class Trie:

    def __init__(self):
        self.seeds={}
        self.is_end=False

    def insert(self, word: str) -> None:
        node=self
        for char in word:
            if char not in node.seeds:
                node.seeds[char]=Trie()
            node=node.seeds[char]
        node.is_end=True

    def search(self, word: str) -> bool:
        node=self
        for char in word:
            if char not in node.seeds:
                return False
            node=node.seeds[char]
        return node.is_end

    def startsWith(self, prefix: str) -> bool:
        node=self
        for char in prefix:
            if char not in node.seeds:
                return False
            node=node.seeds[char]
        return True