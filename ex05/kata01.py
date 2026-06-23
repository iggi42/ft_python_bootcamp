# The kata variable is always a dictionary and can only be filled with strings.
kata = {
'Python': 'Guido van Rossum',
'Ruby': 'Yukihiro Matsumoto',
'PHP': 'Rasmus Lerdorf',
}

for k, v in kata.items():
	print(f"{k} was created by {v}")
