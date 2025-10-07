# 1
numbers = [7, 3, 9, 1, 4]
numbers.sort()
print(numbers)

# 2
numbers = [2, 8, 5, 1]
numbers.sort(reverse=True)
print(numbers)

# 3
words = ["banana", "apple", "cherry"]
words.sort()
print(words)

# 4
words = ["python", "ai", "informatics", "data"]
sorted_words = sorted(words, key=len)
print(sorted_words)

# 5
numbers = [-5, 2, -1, 7, -3]
sorted_numbers = sorted(numbers, key=abs)
print(sorted_numbers)

# 6
words = ["car", "dog", "apple", "sun"]
words.sort(key=lambda w: w[-1])
print(words)

# 7
data = [(1, 5), (2, 3), (4, 1)]
data.sort(key=lambda x: x[1])
print(data)

# 8
people = [
    {'name': 'Aida', 'age': 23},
    {'name': 'Dias', 'age': 19},
    {'name': 'Mira', 'age': 25}
]
people.sort(key=lambda person: person['age'])
print(people)

# 9
numbers = [5, 8, 2, 7, 4, 9, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
even_numbers.sort()
print(even_numbers)

# 10
students = [
    {"name": "Aliya", "course": 2, "gpa": 3.4},
    {"name": "Dana", "course": 1, "gpa": 3.9},
    {"name": "Erik", "course": 2, "gpa": 3.8},
    {"name": "Madi", "course": 1, "gpa": 3.1}
]
second_year_students = list(filter(lambda s: s['course'] == 2, students))
second_year_students.sort(key=lambda s: s['gpa'], reverse=True)
print(second_year_students)

# 11
words = ["river", "road", "angel", "girl", "lonely"]
sorted_words = sorted(words, key=lambda w: w[1])
print(sorted_words)
