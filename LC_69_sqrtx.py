class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        high = x
        low = 0
        temp = 0

        while low<=high:
            mid=(low+high)//2
            if mid*mid<=x:
                temp=mid
                low=mid+1
            else:
                high=mid-1
        return temp
        