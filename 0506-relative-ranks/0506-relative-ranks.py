class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        hashmap={}
        new_score=sorted(score,reverse=True)

        # if len(new_score)>=0:
        for i in range(len(new_score)):
            if i==0:
                hashmap[new_score[0]]="Gold Medal"
            elif i==1:
                hashmap[new_score[1]]="Silver Medal"
            elif i==2:
                hashmap[new_score[2]]="Bronze Medal"
            else:
                hashmap[new_score[i]]=str(i+1)
        ans=[]
        for i in score:
            ans.append(hashmap[i])
        return ans

    

        