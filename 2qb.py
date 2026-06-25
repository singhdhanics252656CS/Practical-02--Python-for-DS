numbers = [12, 45, 23, 67, 34]
print("Largest number:", max(numbers))

dup_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(dup_list))
print("List without duplicates:", unique_list)

even_count = sum(1 for n in numbers if n % 2 == 0)
print("Count of even numbers:", even_count)

user_list = []
for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    user_list.append(num)
print("User entered list:", user_list)

def average(lst):
    return sum(lst) / len(lst)

print("Average of numbers:", average(numbers))

string = "Python"
char_list = list(string)
print("List of characters:", char_list)

words = ["Python", "is", "fun"]
joined_string = " ".join(words)
print("Joined string:", joined_string)
