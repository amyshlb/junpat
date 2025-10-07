sentences = ["Python is fun", "map function is useful", "practice makes perfect"]
print(list(map(lambda s: len(s.split()), sentences)))