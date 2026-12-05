# Create a list containing duplicate numbers. Convert it into a tuple and a set. Print all three collections and explain the duplicate-removal behaviour of the set.

num = [10,20,30,40,50]

num_tuple= tuple(num)
num_tuple1= type(num)

num_set = set(num)
num_set1 = type(num)

print("tuple",num_tuple)
print("tuple",num_tuple1)
print("set",num_set)
print("set",num_set1)