class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1

        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                elif largest > d > second:
                    second = d

        return second