class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minn = 1
        maxx = max(piles)
        def eat(n):
            return sum((b + n - 1) // n for b in piles)

        while minn < maxx:
            m = (minn + maxx) // 2
            if eat(m) <= h:
                maxx = m      # m works, but something smaller might too
            else:
                minn = m + 1  # too slow
        return minn