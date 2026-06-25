nested_tuple = (
    ("Python for Data Science", 301),
    ("Theory of Computation", 302),
    ("Scala for Data Science", 303)
)

sorted_subjects = sorted(nested_tuple, key=lambda x: x[1])

print("Sorted Subjects (by subject code):", sorted_subjects)
