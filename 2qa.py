my_tuple = (10, "Python", 3.14, True, "Data")
print("Tuple with 5 elements:", my_tuple)

print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])

print("Middle 3 elements:", my_tuple[1:4])

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
print("Concatenated tuple:", tuple1 + tuple2)

print("Reversed tuple:", my_tuple[::-1])

print("Count of 'Python':", my_tuple.count("Python"))

print("Index of 3.14:", my_tuple.index(3.14))

print("Is 'Data' in tuple?", "Data" in my_tuple)

my_list = [1, 2, 3, 4]
converted_tuple = tuple(my_list)
print("Converted tuple:", converted_tuple)

num_tuple = (9, 2, 5, 1, 7)
sorted_tuple = tuple(sorted(num_tuple))
print("Sorted tuple:", sorted_tuple)

repeat_tuple = ("A", "B") * 3
print("Repeated tuple:", repeat_tuple)

try:
    my_tuple[0] = 99
except TypeError as e:
    print("Tuple immutability test: Error occurred ->", e)
