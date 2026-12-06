# Start with the string "56.8". Convert it into a float, then an integer, then a string, and finally a Boolean. Print the value and type at every step.

a = str("56.8")

a_float = float(a)
print(a_float , type(a_float))

a_integer = int(a_float)
print(a_integer , type(a_integer))

a_string = str(a_integer)
print(a_string , type(a_string))

a_boolean = bool(a_string)
print(a_boolean , type(a_boolean))