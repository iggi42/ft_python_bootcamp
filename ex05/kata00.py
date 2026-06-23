# The kata variable is always a tuple and can only be filled with integers.
kata = (19,42,21)

print(f"the {len(kata)} numbers are: {', '.join(map(str, kata))}")
