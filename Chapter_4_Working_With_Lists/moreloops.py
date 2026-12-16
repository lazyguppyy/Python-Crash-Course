#Objective: All versions of foods.py in this section have avoided using for loops when printing, to save space. Choose a version of foods.py, and write two for loops to print each list of foods.

liked_flavors = ["chocolate", "strawberry", "hazelnut"]

disliked_flavors = ["coconut", "ube", "caramel"]

print(f"I like these flavors in desserts: ")

for flavors in liked_flavors:
  {
    print("-", flavors)
  }

print()

print(f"I don't like these flavors in desserts: ")

for flavors in disliked_flavors:
  {
    print("-", flavors)
  }