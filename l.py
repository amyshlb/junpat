nums = [10, 20, 30, 40]
print(list(map(lambda x: x + 5, nums)))




data = ["1", "2", "3", "4", "5"]
print(list(map(int, data)))


words = ["python", "map", "lambda", "function"]
print(list(map(str.capitalize, words)))

a = [2, 4, 6]
b = [1, 3, 5]
print(list(map(lambda x, y: x + y, a, b)))

sents = ["Python is fun", "map function is useful", "practice makes perfect"]
print(list(map(lambda s: len(s.split()), sents)))

celsius = [0, 10, 20, 30, 40]
print(list(map(lambda c: int(c * 9/5 + 32), celsius)))

from typing import List
def clean_numbers(strings: List[str]) -> List[int]:
    return list(map(int, map(str.strip, strings)))

print(clean_numbers(["  +10", " -20 ", "30", "   40"]))
print(clean_numbers(["001", "  -002 ", " +300"]))
