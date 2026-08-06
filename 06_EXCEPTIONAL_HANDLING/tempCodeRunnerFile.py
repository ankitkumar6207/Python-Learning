class InvalidAgeError(Exception):
    pass
try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("You are not eligible to vote.")

    print("You are eligible to vote.")

except InvalidAgeError as e:
    print("Error:", e)