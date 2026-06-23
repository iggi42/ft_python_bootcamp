import sys

if(len(sys.argv) < 2):
	sys.exit(1)

if(len(sys.argv) > 2):
	print("too many arguments")
	sys.exit(1)

try:
	value = int(sys.argv[1])
except ValueError:
	print("not a number");
	sys.exit(1)

if(value == 0):
	print("I'm Zero.")
elif (value % 2 == 0):
	print("I'm Even.")
else:
	print("I'm Odd.")

