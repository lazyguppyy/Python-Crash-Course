#Objective: Using one of the programs you wrote in this chapter, add several lines to the end of the program that do the following.

#Print the message, 'The first three items in the list are:". Then use a slice to print the first three items from that program's list."

favorite_books = ["Lord of the Flies", "No Longer Human", "schoolgirl", "The Convenience Store Woman", "I Want to Die But I Want to Eat TTeokbokki", "Thornhedge", "Wolfpack", "The Handmaid's Tale", "Olive's Ocean"]

print(f"The first three books in my favorites list are: {", " .join(favorite_books[:3])}.\n")

#Print the message, 'Three items from the middle of the list are:". Then use a slice to print three items from the middle of the list."
print(f"Three items from the middle of my list are: {", " .join(favorite_books[3:6])}.\n")

#Print the message, "The last three items in the list are:". Then use a slice to print the last three items in the list.
print(f"The last three books in my favorite's list are: {", " .join(favorite_books[6:9])}.\n")
