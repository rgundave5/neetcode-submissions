class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x

        while l <= r:
            mid = (l + r) // 2
            sqrd = mid * mid
            if sqrd < x:
                l = mid + 1
            elif sqrd > x:
                r = mid - 1
            else:
                return mid
        return r