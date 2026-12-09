class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seq = set()
        left , right = 0, 0
        counter = 0

        while right<len(s):
            # if s[right] is already in the set.
            if s[right] in seq:
                while s[left]!=s[right]:
                    seq.discard(s[left])
                    left += 1
                seq.discard(s[left])
                left += 1
            seq.add(s[right])
            counter = max(counter, len(seq))
            right += 1
        
        return counter
            