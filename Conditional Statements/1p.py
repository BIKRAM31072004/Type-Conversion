# if(4<5):
#     print("very good")

# a=6
# if(a%2==0):
#     print("it is even number")
# else:
#     print("it is odd number") 


# age=-13 
# if(age>=18):
#     print("eligible for vote")
# elif(age<=0):
#     print("invalide age")    
# else:
#     print('not eligible for vote')         

# score=600   
# total_mark=600
# s=100

# #your_grade=420/600*100
# avg=score/total_mark*s
# print(avg)

# if(avg<=100 and avg>=90):
#     print("your grade is A")
# elif(avg<=89 and avg>=80):
#     print("your grade is B")
# elif(avg<=79 and avg>=70):
#     print("your grade is C")
# elif(avg<=69 and avg>=60):
#     print("your grade is D")
# elif(avg<=59 and avg>=50):
#     print("your grade is E")   
# else:
#     print("fall")              

# year =2000

# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Leap year")
# else:
#     print("Not a leap year")


# ch = input("Enter a character: ")

# # if ch in "aeiouAEIOU":
# #     print("Vowel")
# # else:
# #     print("Consonant")


# #Check if a number is divisible by both 3 and 5.
# a=15

# if(a%3==0 and a%5==0):
#     print("divisible both") 
# else:
#     print("do not divisible")    

# temp=74
# if(temp<=0):
#     print("tempture is freezing")
# elif(temp>=1 and temp<=30):
#     print("trmpture is nurmal")
# elif(temp>=31):
#     print("tempture is hot")    


# text=""
# if(len(text)==0):
#     print("no writen it is empty")

# else:
#     print("no empty")



 #------------------------------------------------------------------------------------------------------------------------------------------------------------       
#Nested Conditions

# card = int(input("Enter card number: "))
# pin = int(input("Enter PIN: "))

# if card == 3004:
#     print("Card is valid")

#     if pin == 7890:
#         print("PIN is valid")
#     else:
#         print("PIN is invalid")
# else:
#     print("Card is invalid")

#
#Create a login system: check if the username exists; if yes, check if the password matches.
 
# a = input("Enter the name: ")
# b = input("Enter password: ")

# if a == "bikram":
#     print("Name exists")

#     if b == "12345":
#         print("Password is correct")
#         print("Welcome to our system")
#     else:
#         print("Password is incorrect")
# else:
#     print("Name does not exist")

# a=int(input("enter your age"))
# b=input("enter weekday and weekand")
# if a<13:
#     if b=="weekend":
#         print("ticket price 150")
#     else:
#         print("ticket price 100")    

# elif a<60:
#     if b=="weekend":
#         print("ticket price 250")
#     else:
#         print("ticket price 200")    
# else:
#     if b=="weekend":
#         print("ticket price 170")
#     else:
#         print("ticket price 130")    

# a=int(input("enter your 1st no"))
# b=int(input("enter your 2nd no"))
# c=int(input("enter your 3rd no"))
# if a>b:
#     if(a>c):
#         print("c is gratest",c)
#     else:
#         print("a is gratest",c)   

# else:
#      if(b>c):
#          print("b is graier" ,b)

#      else:
#          print("c is grater ",c)    

# income=int(input("enter yr framily income"))
# academic_percentage=int(input("enter yr academic percentage"))

# if income<=60000:
#     print("ok")
#     if academic_percentage>60:
#         print("are you eligibility")
#     else:
#         print("are you not eligibility")  
# else:
#     print("your income is high")
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------          
#Loops
#41. Print numbers from 1 to 10 using a for loop and range()
# for i in range(1,10):
#     print(i)

#42. Print all even numbers between 1 and 20 using range(start, stop, step).
# for i in range(1,20,2):
#     print(i)

#43. Iterate through a string "Python" and print each character on a new line.    
# a="python" 
# for i in a:
#  print(i)

#Find the sum of all numbers from 1 to 50 using a for loop.
# a=0
# for i in range(1,101):
#    a=a+i
# print(a) 
 
#Print the multiplication table of a given number (e.g., 5).
    
# s=int(input("enter the number"))
# for i in range(1,s+1):
#     print(f"{s} X{i} = {s*i}")
#factorial of a number

# n=int(input("enter the number"))
# mul=1
# for i in range(1,n+1):
#     mul=mul*i
# print(mul)    

#. Count how many vowels are in a given string using a for loop.
# text=input("Enter text")
# count=0
# for i in text:
#    if i in "aeiouAEIOU":
#       count+=1
# print(count)    

#Print numbers from 10 down to 1 in reverse order using range().
# a=10
# for i in range(a,0,-1):
#     print(i)

# for i in range(1,6):
#     for j in range(i):
#         print("*" ,  end=" ")
#     print()


#----------------------------------------------------------------------------------------------------------------------------------------------
#  while loop
# i=1
# while i<=5:
#     print(i)
#     i+=1

#Create a countdown timer starting from 10 down to 0, ending with "Lift off!".
# import time
# s=10
# while s>=0:
#     print(s)
#     time.sleep(1)
#     s-=1
# print("left off!")


# import time
# i=100
# while i>=0:
#     print(i)
#     time.sleep(1)
#     i-=1
# print("time off")    

# Write a password retry loop that allows a user 3 attempts to enter the correct code
# password=1234
# a=0
# while a<3:
#     r=int(input("enter the password"))
#     if password==r:
#         print("password is currect")

#     else:
#         print("wring password")
#         a+=1        
# if  a==3:
#     print("Too many attempts. Access denied.")   






# correct_password = "1234"
# attempts = 0

# while attempts < 3:
#     password = input("Enter password: ")

#     if password == correct_password:
#         print("Correct password!")
#         break
#     else:
#         print("Wrong password!")
#         attempts += 1

# if attempts == 3:
#     print("Too many attempts. Access denied.")





# while True:
#     text=input("enter somethink")

#     if text=="quit":
#         break

# print("program end")    


# #Find the sum of digits of a number using a while loop.
# n=int(input("enter the number"))
# sum=0
# while n>0:
#     dig=n%10
#     sum=sum+dig
#     n=n//10
# print("sum of dig ",sum)

#Reverse an integer (e.g., input 123, output 321) using a while loop.
# n=int(input("enetr the number"))
# rev=0
# while n>0:
#     dig=n%10
#     rev=rev*10+dig
#     n=n//10

# print("reverse",rev)   



# Keep doubling a number starting from 1 until it exceeds 1000
# n=1  
# while n<=1000:
#     print(n)
#     n=n*2

#Check if a number is a palindrome using a loop.
# n=int(input("enter the no"))
# p=n
# rev=0
# while n>0:
#     dig=n%10
#     rev=rev*10+dig
#     n=n//10
# if p==rev:
#     print("palindromt")
# else:
#     print("not a palindrome")
        
# n=int(input("enetr no"))
# a=1
# while(a>0):
#     p=n
#     rev=0
#     while n>0:
#         dig=n%10
#         rev=rev*10+dig
#         n=n//10
#     if p==rev:
#         print("palindromt")
#     else:
#       print("not a palindrome")
#       a-=1
# n = int(input("Enter no: "))
# a = 1

# while a > 0:
#     p = n
#     rev = 0

#     while n > 0:
#         dig = n % 10
#         rev = rev * 10 + dig
#         n = n // 10

#     if p == rev:
#         print("Palindrome")
#     else:
#         print("Not a palindrome")

#     a -= 1


#Find the first 2000 palindrome numbers
#Use this if you want a total count of 2000 palindrome numbers generated sequentially

# count=0
# palindrome=[]

# for i in range(1,2000):
#     p=i
#     t=i
#     rev=0
#     while t>0:
#         dig=t%10
#         rev=rev*10+dig
#         t=t//10
#     if p==rev:
#         count+=1
#         palindrome.append(p)
# print(f"count",count)  
# print(f"list",palindrome)     
# 
#Simulate a simple ATM withdrawal loop where balance decreases until it hits zero.


# balance=56000
# while balance>0:
#     print("your current blance",balance)    
#     withdrawal=int(input("enter the with amount "))
#     if withdrawal<=balance:
#         balance-=withdrawal
#         print("Withdrawal successful!")
#         print(f"{withdrawal} amount of withdrawal ")
        
#         print("current blance",balance)
#     else:
#         print("insufficient balance")  
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# break, continue, pass


# print("Balance is zero. Account empty.")
#76. Use a for loop from 1 to 10, but use break to stop the loop entirely when it reaches 5.
# n=10
# for i in range(1,n+1):
#     print(i)

#     if i==5:
#         break


# Use a for loop from 1 to 10, but use continue to skip printing the number 5.
# for i in range(1,11):
    
#     if i==5:
#         continue
#     print(i)
#Print only the odd numbers from 1 to 10 by using continue to skip evens.

# for i in range(1,11):
#      if i%2==0:
#           continue
#      else:
#           print("odd no is",i)

# n=input("enter somthing")
# j=input("what are find latter")
# for i in n:
#     if i==j:
#         print("latteris found" ,j)
#         break
#     else:
#         print("latter is not found")    

#infinitely loop
import time
n=int(input("enter the no"))
while True:
    print(n)
    time.sleep(1)





    











  
     