import string

def text_analyzer(input_string=None):
	if (input_string is None):
		input_string = input("What is the text to analyze? ")
	if not isinstance(input_string, str):
		print("WTF, not a string")
		return
	def c(char_class):
		return sum([ input_string.count(cc_el) for cc_el in char_class ])
	print(f"{c(string.printable)} printables")
	print(f"{c(string.ascii_uppercase)} upper")
	print(f"{c(string.ascii_lowercase)} lower")
	print(f"{c(string.punctuation)} punctation")
	print(f"{c(string.digits)} digits")

if __name__ == '__main__':
	text_analyzer(None)
