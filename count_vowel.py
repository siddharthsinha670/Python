# 6. Count Vowels: Take a string and count its vowels by iterating through its characters.

text = input("Enter the string : ")

vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch in vowels:
        count += 1

print("Total vowels =",count)        


