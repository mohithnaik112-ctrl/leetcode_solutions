class Solution:
    def secondHighest(self, s: str) -> int:
        a = set()
        for i in s:
            if i.isdigit():
                a.add(int(i))
        a = sorted(a)
        if len(a) >= 2:
            return a[-2]
        return -1