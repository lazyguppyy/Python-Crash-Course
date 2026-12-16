#Objective: Start with your pizzas.py program. Make a copy of the list of pizza, and call it friend_pizzas. Then, do the following:

my_pizzas = ["cheese", "pineapple", "pepperoni"]

friend_pizzas = ["cheese", "pineapple", "pepperoni"]

#Add a new pizza to the original list

my_pizzas.append("mandarins")

#Add a different pizza to the list friend_pizzas

friend_pizzas.append("veggies")

#Prove that you have two separate lists. Print the message, "My favorite pizzas are:," and then use a for loop to print the first list. Print the message, "My friend's favorite pizzas are:," and then use a for loop to print the second list. Make sure each new pizza is stored in the appropriate list.

print(f"My favorite pizzas are: ")

for pizzas in my_pizzas:
  {
    print("-", pizzas)
  }

print()

print(f"My friend's favorite pizzas are: ")

for pizzas in friend_pizzas:
  {
    print("-", pizzas)
  }