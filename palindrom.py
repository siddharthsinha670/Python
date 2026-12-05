# write a list finction that takes a stirng input and cheack if its palindome or not .

def palindrome(s):
    s = str(s)
    rev = s[::-1]
    if s == rev:
        return "palindrome"
    else:
        return "not palindrome"

num = input("Enter a string or number: ")
result = palindrome(num)
print(result)
