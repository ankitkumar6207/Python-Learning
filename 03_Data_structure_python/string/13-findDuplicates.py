# 13. Find All Duplicate Character

s = "programming"

duplicate = []

visited = []

for ch in s:

    if ch not in visited:
        visited.append(ch)

    elif ch not in duplicate:
        duplicate.append(ch)

print(duplicate)