def is_anagram(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())

print(is_anagram("listen", "silent"))
# True

print(is_anagram("hello", "world"))
# False



# without sorted 
def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False

    count = {}

    for char in str1:
        count[char] = count.get(char, 0) + 1

    for char in str2:
        if char not in count:
            return False

        count[char] -= 1

        if count[char] < 0:
            return False

    return True

print(is_anagram("listen", "silent"))
# True