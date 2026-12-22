# (Once again, this is about my friends 😂) Well,
#  I want to share my friends' ages with you.

My_friends_ages = {"mohamad": 12, "amir": 15, "hosein": 16,

                   "asghar": 15, "hafez": 14}

print(My_friends_ages)

# Well, I’ve forgotten Ali’s age, so I’ll use this method instead.

My_friends_ages["ali"] = 15
print(My_friends_ages)

# And now I’ve entered Mohammad’s age incorrectly.
My_friends_ages["mohamad"] = 14
print(My_friends_ages)

# Right now, I want to remove the name of one of my friends.
del My_friends_ages["hafez"]
print(My_friends_ages)

# Alright, now I want to find out whether the
#  name "Asghar" is in this dictionary or not.

print("asghar" in My_friends_ages)


# For the item as well
print(My_friends_ages.items())


# We can also use "for" in the dictionary.
for i in My_friends_ages.items():
    print(i)


# Alright, now we’ll set up placeholders for the value and the key,
#  and then generate the output.

for a, b in My_friends_ages.items():
    print(a, b)

# And if you just want the key, for example
for d in My_friends_ages.keys():
    print(d)
