n=int(input("enter number: "))
def isPalindrome(x):
    a=str(x)
    return a==a[::-1]
print(isPalindrome(n))
