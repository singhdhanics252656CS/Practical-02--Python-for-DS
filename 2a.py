subject1 = ("Python for DS", 301)
subject2 = ("Theory of Computation", 302)
subject3 = ("Scala for DS", 303)
nested_tuple = (subject1, subject2, subject3)
print("Nested Tuple:", nested_tuple)

print("First subject tuple:", nested_tuple[0])
print("Name of second subject:", nested_tuple[1][0])

print("Last subject tuple (negative index):", nested_tuple[-1])
print("Name of last subject:", nested_tuple[-1][0])

print("\nAll Subjects:")
for subject in nested_tuple:
    print(f"Subject Name: {subject[0]}, Code: {subject[1]}")

print("\nSHETH L.U.J. AND SIR M.V. COLLEGE")
print("SUBJECT: Python for DS")
print("Asst. Prof. Jyoti Chauhan")

reversed_tuple = nested_tuple[::-1]
print("\nReversed Tuple:", reversed_tuple)

sliced_tuple = nested_tuple[0:2]
print("Sliced Tuple (first two subjects):", sliced_tuple)

subject4 = ("Computer Networks", 304)
updated_tuple = nested_tuple + (subject4,)
print("After Concatenation:", updated_tuple)

try:
    nested_tuple[0][1] = 999
except TypeError as e:
    print("\nTuple Immutability Test: Error occurred ->", e)
