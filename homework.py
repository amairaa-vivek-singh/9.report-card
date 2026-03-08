# Complete the previous homework from brightchamps
# Make a list of all the cities you have visited using nested list #@did not understand
cities_visited = [
    ["Mumbai","bangelore","delhi","agra", "varanasi"],
    ["Paris","les mathes,"],
    ["Doha","wenis","milan","Baden-baden","dusserldorf"],
]
# make a calculator app using functions, loops, variables, mathematical operations

print("----------/Welcome to Pink calculator/-------------")
 
a=int(input("Enter your first number :"))
print("press 1 for addition , press 2 for substraction , press 3 for multiplication , press 4 for division") 
choice = int(input("What is your choice ?"))
b=int(input("Enter your second number :"))
add= a+b
sub= a-b
multiplication= a*b 
division= a/b

if choice==1 :
    print(" addition = " ,add) 

elif choice==2:
    print("substraction =" ,sub)

elif choice==3:
    print("multiplication =" ,multiplication)

elif choice==4:
    print("division =" ,division)

else:
     print("Put a valid option !")


    


