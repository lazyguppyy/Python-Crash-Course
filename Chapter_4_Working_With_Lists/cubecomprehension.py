#Objective: Use a list comprehension to generate a list of the first 10 cubes.

cube_comprehension = [cube ** 3 for cube in range(1,11)]
print(cube_comprehension)