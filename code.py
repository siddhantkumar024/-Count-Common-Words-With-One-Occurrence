class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        d={}
        d2={}
        for word in words1:
            if word not in d:
                d[word]=1
            else:
                d[word]+=1
        for word in words2:
            if word not in d2:
                d2[word]=1
            else:
                d2[word]+=1
        c=0
        for wrd in d:
            if d[wrd]==1:
                if wrd in d2 and d2[wrd]==1:
                    print(wrd,count)
                    c+=1   
        return c
        
