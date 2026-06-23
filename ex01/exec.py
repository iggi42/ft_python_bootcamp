import sys
print(' '.join(map(lambda s: s[::-1].swapcase(), sys.argv[1::])))
