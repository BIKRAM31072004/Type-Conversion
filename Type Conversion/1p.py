#Convert the string "123" into an integer using int(), add 10 to it, and print the result.
# a="208"
# print(a)
# b=int(a)
# b+=32
# print(b)

#Convert the float 45.89 into an integer using int(). Observe what happens to the decimal part and print it.
# a=45.89
# b=int(a)
# print(b)

#Integer to String Conversion
# a=100
# b=str(a)
# print(b,type(b))


#Implicit Type Conversion (Coercion)
#Add an integer 5 and a float 2.5. Print the result and check its data type using type() to see how Python automatically promotes the integer to a float.
# a=5
# b=2.5
# c=a+b
# print(c,type(c))


#String to Float Conversion
#Convert a numeric string "3.14159" into a float using float() and multiply it by 2.
# pi="3.14159"
# a=float(pi)
# c=a*2
# print(c,type(c))

#Handling a ValueError in Conversion
#Try converting a non-numeric string "Hello" into an integer. Run it to observe the ValueError Python throws. (Comment it out afterward so your script doesn't crash).
# a="hello"
# b=int(a)
# print(a,type(a))

#Boolean to Integer Conversion
#Convert the boolean values True and False into integers using int() and print their numeric equivalents.

a=(int(True))
print(a,type(a))

#83. Integer to Boolean Conversion
#Convert the integers 0 and 5 into booleans using bool(). Note that 0 evaluates to False, while any non-zero number evaluates to True
a=bool(100)
print(a,type(a))

#87. Float to String Formatting for Concatenation
#Calculate the division of 10 / 3, convert the resulting float into a string, and concatenate it into a sentence.
a=10/3
b=str(a)
print("result is"  , a ,type(a))

price_str = "49.99"
price_float = float(price_str)
total_with_tax = price_float * 1.10
final_message = "$" + str(total_with_tax)
print("Total price including tax:", final_message)