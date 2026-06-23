# The kata variable is always a tuple that contains 5 non-negative integers. The first
# integer contains up to 4 digits, the rest up to 2 digits.
kata = (2019, 9, 25, 3, 30)

print(f"{kata[2]:02d}/{kata[1]:02d}/{kata[0]:04d} {kata[3]:02d}:{kata[4]:02d}")
