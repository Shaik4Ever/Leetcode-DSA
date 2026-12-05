from collections import Counter
class Solution:
    def hasMatch(self, s: str, p: str) -> bool:

        #Both Approches Failed BRooooo

        # set1=set(s)
        # for i in p:
        #     if i!="*" and i not in set1 :
        #         return False
        # return True


        # c1=Counter(s)
        # c2=Counter(p)
        # for k,v in c2.items():
        #     if k!="*" and (k not in c1 or v>c1[k]):
        #         return False
        # return True

        a,b=p.split("*")
        i=s.find(a)
        if i==-1:
            return False
        j=s.find(b,i+len(a))
        return j!=-1



        