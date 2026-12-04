n=int(input("enter number: "))
def mySqrt(x):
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
print(mySqrt(n))
        