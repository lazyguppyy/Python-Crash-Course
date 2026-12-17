#Objective: A buffet-style restaurant offers only five basic foods. Think of five simple foods, and store them in a tuple.

thanksgiving_dinner = ("turkey", "stuffing", "mashed potatoes", "corn", "cranberry sauce")

print("Original list of foods the restaurant offers: ")
#Use a for loop to print each food the restaurant offers

for food in thanksgiving_dinner:
  print("-", food)

print()

#Try to modify one of the items, and make sure that Python rejects the change
#thanksgiving_dinner[0] = "ham"

#The restaurant changes its menu, replacing two of the items with different foods. Add a line that rewrites the tuple, and then use a for loop to print each of the items on the revised menu
thanksgiving_dinner = ("turkey", "stuffing", "mashed potatoes", "greenbeans", "macaroni and cheese")

print("New list of foods the restaurant offers: ")

for food in thanksgiving_dinner:
  print("-", food)