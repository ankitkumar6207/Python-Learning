d = {
    'A': 1,
    'B': 2,
    'C': 1,
    'D': 3,
    'E': 2
}

seen = set()
duplicate = set()

for value in d.values():

    if value in seen:
        duplicate.add(value)

    else:
        seen.add(value)

print(list(duplicate))