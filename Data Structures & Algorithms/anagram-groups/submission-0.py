class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort the element and use it as a key. then add the words with the same configurations, wouldn't have to sort twice tho?

        M = {}

        for i in strs:
            # fixed = i.sort()
            fixed = ''.join(sorted(i))
            if fixed not in M:
                # M.add(fixed)=0
                M[fixed]=[]
            M[fixed].append(i)
        
        return list(M.values())

        