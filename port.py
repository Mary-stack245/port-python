# Initialize an empty list named my_list
my_list = []

# Add the following elements: 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Insert the value 15 at index 1
my_list.insert(1, 15)

# Extend my_list with another list: [50, 60, 70]
my_list.extend([50, 60, 70])

# Pop the last element from my_list
my_list.pop()

# Sort my_list in ascending order
my_list.sort()

# Get and print the index of the value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)
