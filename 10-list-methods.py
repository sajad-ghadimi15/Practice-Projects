# Well, I want to share a list of my friends with you. Fortunately,
#  I’ve reconciled with my friend Ali,
#  so I’d like his name to be on the list too.
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.append("ali")
print(My_friends)
# That’s it.


# And now, I also want to add a list of those friends
#  who have stopped talking to me because I don’t speak to Ali.
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.extend(["Amir", "yones", "mohamad ali"])
print(My_friends)


# Well, I forgot to include one of my friends,
#  and I’d like to add him to the list—somewhere
#  after Hossein and Hojjat.
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.insert(3, "hasan")
print(My_friends)


# Alright, now I want to delete the name of one of my friends.
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.remove("mohamad")
print(My_friends)
# As easy as that.


# I want to completely clear out my list of friends—delete them all.
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.clear()
print(My_friends)


# This time, I have a long list from my friend.
My_friends = ["Ali", "Reza", "Sajjad", "Amir", "Mohammad", "Hossein", "Arman",
              "Amirhossein", "Mahan", "Parsa", "Matin", "Kian", "Yasin", "Arian", "Nima"]
# In this list, I want to figure out what position
# Arman is in, but I can't be bothered to count 😂 so...
My_friends.index()
print(My_friends.index("Arman"))
# Python says it's the sixth one, but Python's counting starts from zero.


My_friends = ["amir", "amir", "amir", "hasan", "hosein"]
# Alright, I want to know how many times my friend
# Amir's name has appeared—or come up—in the list.
print(My_friends.count("amir"))

# 3


# I want to sort my friends' names from A to Z,
#  but I just don't have the energy for it, so...
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.sort()
print(My_friends)

# I want to reverse my list:
My_friends = ["amirali", "mohamad", "hosein", "hojat"]
My_friends.reverse()
print(My_friends)


My_friends = ["Ali", "Reza", "Sajjad", "Amir", "Mohammad", "Hossein", "Arman",
              "Amirhossein", "Mahan", "Parsa", "Matin", "Kian", "Yasin", "Arian", "Nima"]
# Okay, I want to delete this list from the third item to the eighth item:
del My_friends[3:8]
print(My_friends)
