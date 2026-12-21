# #Write a script using the type() function to check and print the data type of the number 42.
# a=42
# print(a)
# print(type(a))

# #Check and print the data type of the decimal number 9.81 using the type() function
# b=9.81
# print(b)
# print(type(b))
# #Check and print the data type of the text "Learn Python" using the type() function.
# c="learn python"
# print(c)
# print(type(c))  
# #Python can handle very large integers automatically. Create a variable with a 15-digit number and print it.
# #Floats can also be written with an 'e' or 'E' to indicate scientific notation. Create a float using 1.5e2 and print it.
# scientific_value = 1.5e2
# print(scientific_value)

# #Store the result of a comparison expression (25 > 10) inside a variable called result and print it.
# result=25>10
# print(result)

# #Create two boolean variables, is_coding_fun = True and is_sky_green = False, and print both along with their types.
# is_coding_fun = True
# s_sky_green = False
# print(is_coding_fun,type(is_coding_fun))
# print(s_sky_green,type(s_sky_green))

# #String Concatenation
# b="bikram"
# c="swain"
# a=b+c
# print(a)

# #String Repetition
# rep="code "*4
# print(rep)

# #Finding String Length
# bik="i am bikram swain from jagatsinghpur"
# print(bik,len(bik))

# #Positive String Indexing
# bik="i am bikram swain from jagatsinghpur"
# print(bik[0])

# #negative String Indexing
# bik="i am bikram swain from jagatsinghpur"
# print(bik[-1])

# #Basic String Slicing
# b="biktam swain"
# print(b[2:4])

# b="biktam swain"
# print(len(b))
# print(b[-5:-3])

# #ppercase Method 
# s="good morning"
# print(s.upper())

# #Lowercase Method
# f="GOOD MORNING"
# print(f.lower())

# #Take a word as input and an integer count as input. Multiply the string by that count and print the repeated output.
# word = input("Enter a word: ")
# count = int(input("Enter how many times to repeat it: "))
# print(word *  count)

# #Take three numbers as inputs from the user, find their average, and print the result formatted nicely.
# s1=int(input("enter 1st no :"))
# s2=int(input("enter 2st no :"))
# s3=int(input("enter 3st no :"))

# avg=(s1+s2+s3)/3
# print(avg)

#Take a number input from the user, square it using the ** operator, and print the output.
# number=float(input("enter the number"))
# squaer=number**2
# print(squaer)


#
# b=int(input("enter the kilometer"))
# s=b*1000
# print(f"meter in{s}")


# first=input("enter 1st name")
# second=input("enter 2st name")
# print(f"welcome to the {first} {second}")

# s=float(input("enter the 1st number"))
# d=float(input("enter the 2nd number"))
# g=s/d
# print(g)

# a=int(input("enter the number"))
# d=a%2
# print("even no",a)

# a=int(input("enter 1st number"))
# b=int(input("enter 2st number"))
# a,b=b,a
# print(f"value a is :{a}")
# print(f"value b is :{b}")


# price=int(input("enter the price"))
# quantity=int(input("enter the quantity"))
# total=price*quantity
# print(f"total bill are you payment {total}")

# mark=int(input("enter your secure mark"))
# total_mark=int(input("enter total mark"))
# avg=(mark/total_mark)*100
# print(f"your percentage is :{avg}")


name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

print("\n--- USER PROFILE ---")
print(f"Name: {name}")
print(f"Age:  {age}")
print(f"City: {city}")
print("--------------------")