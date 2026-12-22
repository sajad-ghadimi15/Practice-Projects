# Well, I place a few numbers inside a set,
#  and then use an `if` condition to check
#  whether a specific number is present in that set.

number = {1, 2, 3, 4, 5, 6, 7, 8, 9, }
if 12 in number:
    print("The number you are looking for exists.")
else:
    print("The number you are looking for does not exist.")


# `set` also separates the characters for us—take a look at this, for example.

name = set("sajad")
print(name)
