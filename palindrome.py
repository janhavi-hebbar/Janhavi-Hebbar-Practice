def palindrome(n):
    rev = n[::-1]

    if n == rev:
        print("Palindrome")
    else:
        print("Not a Palindrome")


n = input("Enter a string: ")
palindrome(n)