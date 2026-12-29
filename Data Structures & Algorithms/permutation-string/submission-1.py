class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        for right in range(len(s2)-len(s1)+1):
            temp=s2[right:right+len(s1)]

            if "".join(sorted(s1)) in "".join(sorted(temp)):
                return True
        return False

        