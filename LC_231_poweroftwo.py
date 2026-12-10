num= int(input("enter num: "))
def isPowerOfTwo(n):
        if n <= 0:
            return False

        while n % 2 == 0:
            n = n // 2

        if n == 1:
            return True

        return False
print(isPowerOfTwo(num))