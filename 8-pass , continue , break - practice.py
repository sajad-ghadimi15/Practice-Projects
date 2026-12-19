# Alright, today I want to give you a list of my friends.
My_friends = ["amirali", "amirmohahmad", "ali", "amir"]
# My friend Ali and I had a falling out yesterday, and I don't want his name on the list
for i in My_friends:
    if i == "ali":
        continue
# Mr. Continue is removing our friend Ali's name from the list.


# Well, I realized yesterday that if I don’t talk to Ali,
#  I won’t be able to talk to my other friends either—the
#  ones who came after Ali—because they are closer to him
# than they are to me, and that would mean they wouldn’t talk
# to me either. So...
for m in My_friends:
    if m == "ali":
        break
# Mr. Break also excludes the names of the friends who come
# after Ali—those who are closer to Ali than they are to me;
#  and since I don’t speak to Ali, they don’t speak to me either.
#  Mr. Break leaves these names out as well—or, to put it better,
# he stops the list starting from Ali’s name.


# Look, I want to make a list of people I’d like to have photos with,
#  but the list is quite long. I need to find a way to put this list
# on hold for now so that it doesn’t interfere with the project—I don’t
# want to risk disrupting the project. So...

Individuals = ["ronaldo", "Zuckerberg", "Bill Gates"]

for s in Individuals:
    pass
# As easy as that.
