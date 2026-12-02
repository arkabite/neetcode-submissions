class TrieNode:
    def __init__(self):
        self.children={}
        self.isEndOfWord=False

    def addWord(self,word):
        cur=self

        for i in word:
            if i not in cur.children:
                cur.children[i]=TrieNode()
            cur=cur.children[i]
        
        cur.isEndOfWord=True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows,cols=len(board),len(board[0])
        res=set()
        seen=set()
        root=TrieNode()
        for i in words:
            root.addWord(i)

        cur=root
        
        def dfs(r,c,word,cur):
            if r<0 or c<0 or r>=rows or c>=cols or (r,c) in seen or board[r][c] not in cur.children:
                return 
            
            seen.add((r,c))
            word+=board[r][c]
            cur=cur.children[board[r][c]]
            if cur.isEndOfWord:
                res.add(word)

            dfs(r+1,c,word,cur)
            dfs(r-1,c,word,cur)
            dfs(r,c+1,word,cur)
            dfs(r,c-1,word,cur)
            seen.remove((r,c))
        
        for r in range(rows):
            for c in range(cols):
                dfs(r,c,"",root)
        
        return list(res)
        
