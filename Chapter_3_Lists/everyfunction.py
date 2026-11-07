#Objective: Think of things you could store in a list. For example, you could make a list of mountains, rivers, countries, cities, languages, or anything else you'd like. Write a program that creates a list containing these items and then uses each function introduced in this chapter at least once.

#creating a list
languages = ["Spanish", "French", "German", "Korean", "Japanese", "Chinese", "Russian", "Arabic"]

#using the len() function
print(f"I have many languages that I want to learn.\n")
print(f"In total, there are {len(languages)} languages that interest me.\n")


print(f"The first language I ever learned was {languages[1].title()}.\n")

#modifying elements in a list
languages[7] = "Tagalog"

#append() function
languages.append("Samoan")

#insert()
languages.insert(3, "Dutch")

#quality check
#print(languages)

#del function
print(f"I don't think I actually want to learn {languages[7].title()} anymore.\n")
del languages[7]

#pop() function
difficult_languages = languages.pop(2)
print(f"I hear that {difficult_languages} is quite difficult.\n")

#remove() function
languages.remove("Chinese")
print(f"I removed Chinese because it is also a difficult language to learn.\n")

#sort() function
languages.sort()
print(languages)

#reverse=True
languages.sort(reverse=True)
print(languages)

#reverse again
languages.sort()
print(languages)

#sorted list
print(sorted(languages))

#reverse order
languages.reverse()
print(languages)
languages.reverse()
print(languages)
print()

print(f"Here are the languages that I would like to learn one day: ")
print(f"{languages[0]}, {languages[1]}, {languages[2]}, {languages[3]}, {languages[4]}, {languages[5]}, {languages[6]}.\n")
