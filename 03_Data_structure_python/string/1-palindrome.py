# 1. Check Palindrome


s = "madam"
# true 

# builtins 
s = "madam"
print(s == s[::-1])

# Method 2 (Without Slicing)
s = "madam"

left = 0
right = len(s) - 1

flag = True
while left < right:

    if s[left] != s[right]:
        flag = False
        break
    left += 1
    right -= 1

print(flag)