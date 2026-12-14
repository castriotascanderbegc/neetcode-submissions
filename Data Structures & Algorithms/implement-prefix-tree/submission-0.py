class TrieNode:
    def __init__(self):
        self.children = {}          # keep track of children
        self.isWord = False         # determine if a word ends at this TrieNode

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()      # TrieNode obj as a root

    def insert(self, word: str) -> None:  
        curr = self.root            # start at the root of the Trie
        # iterate through each character in the given word
        for char in word:
            # if character is not present yet
            if char not in curr.children:
                # add it to the map
                curr.children[char] = TrieNode()
            # traverse down the Trie
            curr = curr.children[char]
        # mark the last character as the end of the word
        curr.isWord = True
        

    def search(self, word: str) -> bool:
        curr = self.root            # start at the root of the Trie
        # iterate through each character in the given word
        for char in word:
            # if character is not present, immediately return False
            if char not in curr.children:
                return False
            # keep traversing down the Trie
            curr = curr.children[char]
        return curr.isWord          # return whether we found the word or not
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root            # start at the root of the Trie
        # iterate through each character in the given prefix
        for char in prefix:
            # if character is not presnet, immediately return False
            if char not in curr.children:
                return False
            # keep traversing down the Trie
            curr = curr.children[char]
        
        # we found the given prefix
        return True

        
        